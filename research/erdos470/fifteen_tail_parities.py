"""Necessary index for an affine tail of 15 with bounded even-exponent count."""
from functools import lru_cache
from math import gcd
from factor_design import prime

@lru_cache(20000)
def next_tail(lo,s):
    p=lo|1
    while not ((p>30+s or p-15-s in (-2,2,4,8)) and prime(p)):
        p+=2
    return p

def feasible(rank,budget,shift,accept=None):
    t=(30+shift)//6
    # All tail primes exceed t. A common divisor of k and sigma(k)
    # would therefore contradict 4 sigma(k)=5k+t.
    assert t < 15+shift-2
    nonfive=t
    while nonfive%5==0:
        nonfive//=5
    forbidden=nonfive*(1 if t%5==0 else 5)
    def visit(ps,lo,r,evens,A,B):
        if not r:
            return ps if A>B and (accept is None or accept(ps)) else None
        q=next_tail(lo,shift)
        while A*q**r>B*(q-1)**r:
            # If a smaller odd-exponent prime had q dividing its
            # successor, q would divide sigma(k). For odd primes in
            # increasing order this is impossible automatically.
            must_even=gcd(q+1,forbidden)>1 or any((q+1)%p==0 for p in ps)
            left=evens-int(must_even)
            if left>=0:
                # Ignoring conflicts among future primes only raises this
                # upper estimate. Spend the remaining exceptions on the
                # earliest primes that conflict with the current support.
                a,b=A*q,B*(q-1)
                v=q
                spare=left
                for _ in range(r-1):
                    while True:
                        v=next_tail(v+2,shift)
                        bad=gcd(v+1,forbidden)>1 or (v+1)%q==0 or any((v+1)%p==0 for p in ps)
                        if not bad or spare:
                            spare-=int(bad)
                            break
                    a*=v
                    b*=v-1
                if a>b:
                    hit=visit(ps+(q,),q+2,r-1,left,A*q,B*(q-1))
                    if hit:return hit
            q=next_tail(q+2,shift)
        return None
    return visit((),15+shift-2,rank,budget,4,5)

if __name__=='__main__':
    for r in range(13,20):
        for b in range(r+1):
            for s in range(12,5*r-15+3,12):
                hit=feasible(r,b,s)
                if hit:break
            if hit:
                print(r,b,s,hit,flush=True)
                break
