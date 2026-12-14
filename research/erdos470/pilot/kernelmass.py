"""Compare the successor test with direct square-root checks on squarefree kernels."""
from math import isqrt
from collections import Counter
from functools import cache
import json
from pathlib import Path
assert __debug__
L=250000
spf=list(range(L+2))
for p in range(2,isqrt(L+1)+1):
    if spf[p]==p:
        for j in range(p*p,L+2,p):
            if spf[j]==j:spf[j]=p
def factors(n):
    while n>1:
        yield spf[n]
        n//=spf[n]
@cache
def odd_successors(p):
    return set(factors(p+1))-{2}
def allowed(K,b,r):
    return pow(-b*K,(r-1)//2,r)==1
def direct(K,b,r):
    return any((K*x*x+b)%r==0 for x in range(1,r))
counts=Counter()
for K in range(3,L+1,2):
    ps=list(factors(K))
    if len(ps)!=len(set(ps)):continue
    q=ps[-1]
    M=K//q
    prior=set().union(*(odd_successors(p) for p in ps[:-1]))
    last=odd_successors(q)
    for b in [1,3,5,7]:
        for cutoff in [2,13]:
            rs={r for r in prior|last if r>cutoff and b%r}
            ok=all(allowed(K,b,r) for r in rs)
            split=all(allowed(K,b,r) for r in prior&rs) and all(pow(b*M,(r-1)//2,r)==1 for r in last&rs)
            assert split==ok
            if K<=3000:assert ok==all(direct(K,b,r) for r in rs)
            if M==b:assert ok==all(allowed(K,b,r) for r in prior&rs)
            if b==1:
                if M==1:assert ok
                if M>1:
                    counts['composite tested at '+str(cutoff)]+=1
                    if ok:counts['passed at '+str(cutoff)]+=1
    if M==1:counts['prime kernels']+=1
    elif len(ps)>=4:counts['at least four primes']+=1
print(dict(counts))
