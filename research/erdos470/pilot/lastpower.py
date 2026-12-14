"""Test the integer reductions, without assuming almost-perfect inputs exist."""
from math import isqrt
from flint import fmpz
from collections import Counter
assert __debug__
counts=Counter()
for B in range(3,2002,2):
    S=2*B-1
    for k in range(1,S,2):
        s=S+k+1
        H=1+k*(s+1)
        q,t=divmod(S*s*(s+1),H)
        counts['floors']+=1
        if not (1<=t<=k and q%2 and q-S>=s):continue
        E=S+t
        F=q-S
        J=2*B*q-F*s
        assert E==S*(q+1)*(s*s+s+1)-2*B*q*s*s
        assert J>0 and E+F==J*(s+1)
        assert (k*E+S*(S+1))%H==0
        m=(q+t)//(s+1)
        b=S-k*m
        assert m*(s+1)==q+t and S*s-k*q==m
        assert b*s==m*(k+1)-k*t and b%2 and b<=1
        if b==1:
            counts['positive']+=1
            assert B==(t+1)//2*k*k+k+1
            if isqrt(B)**2==B and k>10:assert len(fmpz(k).factor())>=2
        else:
            counts['negative']+=1
            l=-b
            assert k*(t-m-l*(m+1))==m-l*(l-1)
            if m==l*(l-1):
                assert q%l==0 and 1<l<q
            else:
                assert l*l>k>m*m and k**3>S*S
for x in range(3,300,2):
    z=x*x
    for F in range(1,x+1):
        assert (F-2)*F+1<z
        counts['residue bounds']+=1
print(dict(counts))
