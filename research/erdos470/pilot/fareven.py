"""Controls for fareven.md. Run with python-flint and assertions."""
from flint import fmpz_poly as Poly, nmod_poly
from collections import Counter
from math import comb
import random
assert __debug__
rng=random.Random(470)
counts=Counter()
# Independently enumerate length multisets by binary factor division.
def shapes(g,lo=2,options=None):
    if g.degree()==0:
        yield ()
    if options is None:options=[i for i in range(2,g.degree()+2) if not g%nmod_poly([1]*i,2)]
    for length in options:
        if length<lo or length>g.degree()+1:continue
        q,r=divmod(g,nmod_poly([1]*length,2))
        if not r:
            for rest in shapes(q,length,options):
                yield (length,)+rest
for b in range(2,11):
    for m in range(3,12,2):
        y=nmod_poly([0,1],2)
        for lengths in shapes((1+y**b)*(1+y**(m*b))):
            counts['shapes']+=1
            p=b&-b
            v=b//p
            if p==1:
                assert lengths==tuple(sorted([2,2,b,m*b]))
            elif v>1:
                assert all((l&-l)<2*p for l in lengths if l%v==0)
            elif 2*b in lengths:
                assert lengths in (tuple(sorted([2*b,2]+[m]*b)),tuple(sorted([2*b,2*m]+[m]*(b-2))))
# Direct check of the odd prime reduction for small moduli.
for prime in (3,5,7,11,13):
    z=nmod_poly([0,1],prime)
    for e in range(2,42,2):
        for n in range(prime):
            A=(z+n+1)*z**e
            B=(z+n)*nmod_poly([1]*(e+1),prime)
            assert A!=B
            r=e+1-(A-B).degree()
            den=B//A.gcd(B)
            counts['local_pairs']+=1
            if den.degree()%(2*r):continue
            a=den.degree()//r
            assert r==2 and e==2*a
            # From B/A the monic denominator is the a-th power of a monic quadratic.
            for i in range(prime):
                for j in range(prime):
                    W=z*z+i*z+j
                    if W**a!=den:continue
                    for k in range(1,prime):
                        V=k*W
                        assert A*V**a!=B*sum(V**t for t in range(a+1))
                        counts['power_candidates']+=1
y=Poly([0,1])
def geom(z,m):
    return (z**m-1)//(z-1)
def mod(p,q):
    return Poly([int(v)%q for v in p.coeffs()])
def perturb():
    return (1+2*rng.randrange(4))*y+2*rng.randrange(4)
for b in (4,8,16,32):
    for m in (3,5,7,9,11):
        U=geom(y,m)
        for double in range(1+(b>=8)):
            for _ in range(5):
                NQ=geom(perturb(),2*b)
                NQ*=geom(perturb(),2*m if double else 2)
                for i in range(b-2*double):
                    NQ*=geom(perturb(),m)
                E=mod((NQ-(y**b-1)*(1+y**(m*b)))//2,2)
                E2=nmod_poly(list(map(int,(E+(1+y**((m-1)*b))*y**b).coeffs())),2)
                U2=nmod_poly([1]*m,2)
                assert E2%U2**(b//2)==0 and E2%U2**(b//2+1)!=0
                if m==3:
                    Z=y**b+U**(b//2)*(y if (b//2)%3==1 else y+1)
                    R=mod(E-(1+y**(2*b))*Z,2)
                    assert not nmod_poly(list(map(int,R.coeffs())),2)%U2**(b//2+1)
                    if b>=8:
                        assert nmod_poly(list(map(int,R.coeffs())),2)%U2**(b//2+2)
                        counts['next_coefficient']+=1
                counts['geometric']+=1
print(dict(counts))
