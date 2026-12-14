"""Exact enclosure of a tail-moment upper estimator, using the 61-smooth theorem."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import heapq
from itertools import count
from math import prod

from density_upper import primes_to


def enclose(P, steps):
    if not 3<=P<=61 or steps<0:
        raise ValueError("the available smooth theorem requires 3 <= P <= 61")
    ps = primes_to(P)[1:]
    end = 2000
    scale = 10**9
    true_upper = sum((F(1,p*p) for p in primes_to(end) if p>P), F(1,end))
    mu = F(-((-true_upper.numerator*scale)//true_upper.denominator),scale)
    @lru_cache(20000)
    def score(A):
        delta = 1-A/2
        z = F(1)
        while delta > mu:
            z *= mu/delta
            delta -= F(1,P+1)
        return z
    serial = count()
    heap = []
    lo = F(0)
    hi = F(0)
    def add(slots,L,U,w):
        nonlocal lo, hi
        if L>=2:
            return
        a,b = (F(0),F(1)) if U>=2 else (score(L),score(U))
        # Enclose the estimator after integrating over this entire exponent box.
        low = w*a
        high = w*b
        low = low.numerator*scale//low.denominator
        high = -((-high.numerator*scale)//high.denominator)
        lo += low
        hi += high
        if slots and high-low>1:
            heapq.heappush(heap, (-(high-low),next(serial),low,high,slots,L,U,w))
    add(tuple((p,p) for p in ps),F(1),prod(F(p,p-1) for p in ps),F(1,2))
    for _ in range(steps):
        if not heap:
            break
        _,_,old_lo,old_hi,slots,L,U,w=heapq.heappop(heap)
        lo-=old_lo
        hi-=old_hi
        # p^length is the next power; its inverse measures the current saturation error.
        i = min(range(len(slots)),key=lambda k: slots[k][1])
        p,v=slots[i]
        rest=slots[:i]+slots[i+1:]
        add(rest,L,U*F(v-1,v),w*F(p-1,p))
        add(rest+((p,p*v),),L*F(p*v-1,p*(v-1)),U,w/p)
    assert 0<=lo<=hi
    print(f"P={P} requested splits={steps} estimator enclosure [{lo}/{scale}, {hi}/{scale}]")
    print("odd weird upper density <=",F(hi,scale),"using the smooth exclusion")
    return lo,hi


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("P",type=int)
    p.add_argument("splits",type=int)
    args=p.parse_args()
    enclose(args.P,args.splits)
