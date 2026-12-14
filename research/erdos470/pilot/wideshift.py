"""Exact tests of wideshift.md. Run with assertions enabled."""
from math import gcd
from collections import Counter
from random import Random
assert __debug__
counts=Counter()
# Enumerate every allowed e using the exact divisibility, without scanning e.
for k in range(2,101,2):
    for L in range(k,3001):
        D=k*L+k+L
        step=D//gcd(k+L,D)
        for j in range(1,(2*(k+L)//k+1)//step+1):
            for sign in (-1,1):
                e=sign*j*step-1
                if (e+L)%2==0 or abs(e)*k>2*(k+L):continue
                I=(e+1)*(k+L)//D
                h=(k+1)*I-e-1
                assert h*D==(e+1)*k*k
                if h==1:
                    assert L==I*k*k-k and e==I*(k+1)-2
                    if I==1:
                        assert e*k==L
                        counts['composite']+=1
                        continue
                    assert I>=3
                if L>=100:
                    assert 10*k*(k*abs(e)-k-L)>=k+L
                    counts['margin']+=1
# Integer interval cover for the shift choices on a broad set of parameters.
rng=Random(470)
for _ in range(100000):
    s=rng.randrange(101,20000,2)
    r=rng.randrange(s+2,2*s+2,2)
    delta=rng.randint(1,r//2)
    j=(r-s+delta-1)//delta
    offsets={0,j-1,j,(j-1)//2}
    starts=sorted({i*delta%r for i in offsets})
    assert max(y-x for x,y in zip(starts,starts[1:]+[r]))<=s
    counts['cyclic']+=1
    if r-s>s*9//10 and delta<s//5:
        r+=s//4
        j=(r-s+delta-1)//delta
        starts=sorted({i*delta%r for i in (0,j-1,j,(j-1)//2)})
        assert max(y-x for x,y in zip(starts,starts[1:]+[r]))<=s
        counts['above']+=1
# Synthetic distinct factors with a small positive final deficiency.
for s in range(21,402,2):
    for r in range(s+2,3*s,2):
        for k in (2,4,6,8):
            t=k*r+1
            F=r*t-s*(r+t+1)
            if F<=0:continue
            l=s*(r+1)*(t+1)//F+1
            l+=1-l%2
            if l<=t:continue
            d=F*l-s*(r+1)*(t+1)
            L=(2*l+r)//(2*r)
            e=l-L*r
            assert (2*(e+1)*(r-s)-d)%(2*r)==0
            D=k*L+k+L
            if d>s or abs(e)*k>2*(k+L):continue
            assert abs((r-s)*D-r*(k+L))<=10*D
            counts['congruence']+=1
# Check the zero-case identity directly against the original deficiency,
# before imposing the final equation. Synthetic choices need not be prime.
from fractions import Fraction as F
for k in range(2,68,2):
    for I in range(1,10):
        for offset in range(1,9):
            y=offset*k*k+1
            r=(k+1)*y**5-y
            s=(k*r-y)//(k+1)
            t=k*r+1
            d=2*I*y
            e=I*(k+1)-1
            L=k*y**3+offset
            l=L*r+e
            C=(k+1)*(y+1)-2*k
            def P(z):
                return (k*z-y)*(k*z+k+2)+2*I*k*(k+1)-(y+1)*e*(k+1)
            residual=r*t*l-s*((r+1)*(t+1)*(l+1)-r*t*l)-d
            assert residual*(k+1)==r*((C*r+2*y)*L-P(r))
            remainder=C*C*P(F(-2*y,C))
            assert remainder<0 and remainder.denominator==1
            assert (C*C*P(r)-remainder)%(C*r+2*y)==0
            counts['zero']+=1
for I in range(1,10):
    for k in (100,1000,10000):
        for w in range(-10,11):
            value=F((I*k+w)*(k-1),k)*(1-F(I,I*(k+1)-1))
            error=value-(I*k+w-2*I)-F(2*I-1-2*w,k)
            assert abs(error)*k*k<=10*(I+abs(w)+1)
            assert value.denominator>1
            counts['quotient']+=1
print(dict(counts))
