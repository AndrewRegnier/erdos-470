"""Standalone checks of the CRT and minimum-tail tests in almosttree."""
from almosttree import compatible,roots
from collections import Counter
from math import gcd,prod
from itertools import combinations
assert __debug__
cases=0
for S in (7,17,23,31,49,119,7**3*17,7*17*23,7**2*17*31,7*17*23*31):
    fs=Counter(dict(roots(S)))
    assert prod(p**a for p,a in fs.items())==S
    # Directly enumerate all square roots, invert the prefix afterwards.
    base=[z for z in range(S) if (2*z*z-1)%S==0]
    for x in range(1,120,2):
        if gcd(x,S)!=1:continue
        bound=min(z*pow(x,-1,S)%S for z in base)
        for b in (bound-1,bound,S):
            assert compatible(x,S,fs,b,Counter())==(b>=bound)
            cases+=1
print('CRT boundary comparisons',cases)
# Verify the lower product condition for actual finite prime tails with
# arbitrary exponent choices, including cases that reach or exceed 2.
tests=0
P=[3,5,7,11,13,17,19,23,29,31,37,41]
for i in range(1,6):
    for k in range(2,6):
        for T in combinations(P[i:],k):
            for a in (2,4,6):
                n=prod(p*p for p in P[:i])
                s=prod(p*p+p+1 for p in P[:i])
                N=n*prod(T)**a
                S=s*prod((p**(a+1)-1)//(p-1) for p in T)
                if S<2*N-1 or s>=2*n:continue
                for j0 in range(i,P.index(T[0])+1):
                    U=s;V=n;lower=1
                    for j,r in enumerate(P[j0:j0+k],1):
                        U*=r;V*=r-1;lower*=r
                        if j>=2 and (2*V-U)*n*lower**2<V:break
                    else:raise AssertionError(T)
                    assert lower<=prod(T)
                    tests+=1
assert tests>0
print('tail lower bounds',tests)
