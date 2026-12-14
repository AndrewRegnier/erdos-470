"""Classify all eligible small-prime supports at the three gaps below twice 105."""
from itertools import combinations
from math import prod
from factor_design import prime

def misses(k,e):
    n=105*k
    bits=1
    for d in range(1,e+1):
        if n%d==0:bits|=bits<<d
    return not ((bits>>e)&1)

def verify():
    for e in range(6,210,12):
        if not misses(1,e):continue
        ps=[p for p in range(11,e+1) if prime(p) and misses(p,e)]
        ok=[]
        for r in range(len(ps)+1):
            for support in combinations(ps,r):
                if misses(prod(support),e):ok.append(frozenset(support))
        maximal=[tuple(sorted(S)) for S in ok if all(not S<T for T in ok)]
        assert all(3*p>e for S in maximal for p in S)
        print(e,maximal)
if __name__=='__main__':verify()
