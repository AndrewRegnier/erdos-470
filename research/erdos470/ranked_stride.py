"""Sufficient full-stride certificates for a primitive box with several fresh primes."""
from functools import lru_cache
from itertools import combinations
from math import gcd, prod


@lru_cache(8192)
def anchors(frozen):
    rows = []
    for size in range(1,len(frozen)+1):
        for selected in combinations(frozen,size):
            m = prod(w for p,s,w in selected)
            if m>100_000:
                continue
            total = prod(s for p,s,w in selected)
            common = gcd(m,total)
            if common==1:
                continue
            ds=[1]
            for p,_,w in selected:
                powers=[1]
                while powers[-1]<w:
                    powers.append(p*powers[-1])
                ds=[d*v for d in ds for v in powers]
            bits=1
            for d in ds:
                if d<m:
                    bits|=bits<<d
            for g in range(3,common+1,2):
                if common%g==0 and all((bits>>x)&1 for x in range(0,total-m+1,g)):
                    rows.append((frozenset(p for p,_,_ in selected),m//g,(total-m)//g,g))
    return rows


def covers_ranked(p, remaining, factors):
    if remaining<1:
        return False
    frozen=tuple((q,s,w) for q,s,w,op in factors if not op)
    if len(frozen)<2:
        return False
    m=prod(w for _,_,w,_ in factors)
    d0=gcd(2*m, prod(s for _,s,_ in frozen))
    available=anchors(frozen)
    if not available:
        return False
    up=prod(q if op else s for q,s,w,op in factors)
    den=prod(q-1 if op else w for q,s,w,op in factors)
    for selected,base,weight,g in available:
        for q,s,w,_ in factors:
            if q in selected:
                continue
            if q>weight+1 or base>q*weight:
                break
            weight=(base+weight)*s-base*w
            base*=w
        else:
            if remaining==1:
                return True
            if base>p*weight:
                continue
            # Every still-deficient prefix has deficiency divisible by d0;
            # its normalized proper weight is nondecreasing under extension.
            if d0*weight >= 2*remaining*g*base:
                return True
            if remaining==2 and up<2*den:
                # Saturated index bounds the smaller unseen prime.
                cap=(4*den-1)//(2*den-up)
                if cap<=weight+1:
                    return True
    return False
