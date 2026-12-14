"""Four close primes of a 1155 core before an unrestricted fifth prime."""
from collections import Counter
from itertools import combinations
from math import prod
from five_tail_small import M,SIGMA,prime

def verify():
    counts=Counter()
    T=SIGMA-M
    W=T-36
    for p in range(M-40,5*M//3+1,2):
        if not prime(p):continue
        for more in combinations([v for v in range(p+2,26*p//25+1,2) if prime(v)],3):
            ps=(p,)+more
            q=ps[-1]
            if SIGMA*prod(ps)*q<=2*M*prod(v-1 for v in ps)*(q-1):continue
            h=q-p
            j=max(0,(p-W+h-2)//h)
            R=18*(1+p+q)+p*j
            assert j<=W and h<=W+1 and T*(1+p+q)-2*R>=2*q
            assert 4*T*p**3>(2*p*p+2*R)*q*q
            assert T*prod(ps)-2*R>M*prod(ps)//p
            C=3*p+18+4*h
            assert M*prod(ps)>32*max(C,R) and R<p*(T-20)
            assert T*prod(ps)-2*max(C,R)>6*M*prod(ps)//8
            assert 2*M-42>p+4*h
            assert 2*M-6>p+18+4*h and 2*M-6>more[0]
            assert M*p**4>4*max(C,R)
            counts['supports']+=1
            counts['narrow' if h<=40 else 'wide']+=1
    print(dict(counts),flush=True)

if __name__=='__main__':verify()
