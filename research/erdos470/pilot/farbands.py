"""Exact controls for farbands.md. Run with python-flint and assertions."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import lcm, prod
from flint import fmpq_poly as Poly
from collections import Counter
assert __debug__
counts=Counter()
for n in (3,4):
    for tail in combinations_with_replacement(range(1,121),n-1):
        ks=(1,)+tail
        L=lcm(*ks)
        a=[L//k for k in ks]
        if sum(a)<=2*L:continue
        for rep in ([-1,0,1,2] if n==3 else [-1]):
            counts['patterns']+=1
            if (sum(a)**2-sum((1 if j==rep else 3)*b*b for j,b in enumerate(a)))%4:
                counts['parity']+=1
                continue
            if n==4 and ks[1]>1:
                assert ks[1:3]==(2,2) and ks[3]%4==2
                counts['division']+=1
                continue
            w=[F(1,k) for k in ks]
            rhs=(sum(w)**3-sum(t**3 for t in w))/12+(w[rep]**3 if rep>=0 else 0)
            assert rep not in (0,1)
            lower=8 if ks[2]==1 else 2
            assert lower>rhs,(ks,rhs)
            counts['variance']+=1
# Synthetic coefficients, including cases which need not be prime.
# Confirm reduction of the exact translated polynomial and division remainder.
x=Poly([0,1])
for k in range(2,403,4):
    for b in range(-11,12,2):
        m=101
        z=[223+x,447+2*x,449+2*x,223*k+b+k*x]
        P=prod(z)
        Q=prod(t+1 for t in z)
        M=m+x*k/(2*k+1)
        f=M*P-(M-1)*Q
        g=(M-1)*Q+3
        def mod2(p):
            return [int(c.p)%2 for c in p.coeffs() if int(c.q)%2]
        for p,bits in [(f,[1,1]),(g,[1])]:
            assert len(mod2(p))==len(p.coeffs())
            assert mod2(p)==bits+[0]*(len(p.coeffs())-len(bits))
        assert g%f
        counts['synthetic']+=1
print(dict(counts))
