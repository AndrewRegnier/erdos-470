"""Local identity and rational exponent checks for productwindow.md."""
from math import gcd,isqrt
from fractions import Fraction as F
assert __debug__

def sigma(n):
    return sum(d+n//d if d*d!=n else d for d in range(1,isqrt(n)+1) if n%d==0)

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

w=F(1,9)
assert 3*w==F(1,3) and w*4*F(3,4)==F(1,3)
assert 4*w-F(1,10)*F(2,3)>F(1,3)
assert F(5,3)-3*4*w==F(1,3)
assert F(3,5)*F(4,3)+F(1,5)==1
assert F(1,3)-F(2,3)*4*w==F(1,27)
# Affine inequalities need only be checked at the endpoints.
for a in (F(0),F(1,45),F(1,27)):
    t=F(1,3)-a
    loss=3*F(3,2)*t-F(4,3)
    assert loss==F(1,6)-F(9,2)*a and 2*a<w
    if a>=F(1,45): assert w-2*a>=loss
    if a<=F(1,45): assert 4*a<w and 2*w-6*a>=loss
print('affine endpoints passed')
primes=[n for n in range(3,200,2) if prime(n)]
linear=0
nontrivial=0
hits=0
for u in range(3,402,2):
    s=sigma(u*u)
    d=2*u*u-s
    if d<=0: continue
    for q in primes:
        if u%q==0:continue
        for j in range(1,6):
            x=q**(2*j)
            D=2*u*u*x-s*((x*q-1)//(q-1))
            if D<=0:continue
            g=gcd(D,u*u*x-1)
            assert (d*q+u*u*(s-2))%g==0
            multiple=u*u*(u*u*(s-2))**(2*j)-d**(2*j)
            assert multiple>0 and multiple%g==0
            assert (q-1)*D==(d*q-2*u*u)*x+s
            assert abs(2*u*u*(q-1)-s*q)%2==1
            linear+=1
            nontrivial+=g>1
    if gcd(s,u)!=1: continue
    # Compare enumeration of ALL modular survivors with progression recovery.
    limit=2500
    brute={p*v*v for p in primes for v in range(1,isqrt(limit//p)+1)
           if (u*u*p*v*v+1)%s==0}
    recovered=set()
    for n in range((-pow(u*u,-1,s))%s,limit+1,s):
        representations=[p for p in primes if n%p==0 and isqrt(n//p)**2==n//p]
        assert len(representations)<=1
        if representations:recovered.add(n)
    assert brute==recovered
    hits+=len(brute)
assert nontrivial and hits
print('local power checks',linear,'nontrivial common moduli',nontrivial)
print('prime times square modular survivors',hits)

# Threshold checks for linearcount.md.
assert F(32,31)*F(3,2)*F(5,4)<2
assert (1+F(3,2))**3<5**2
assert F(4,15)*F(3,4)==F(1,5)
for alpha,upper in [(F(3,5),F(2,5)),(F(9,10),F(3,10)),(1,F(4,15))]:
    assert 2-alpha-3*upper>=F(1,5)
for a in (0,F(1,45)):
    assert 2*a<F(1,15)
    assert F(15,100)+F(1,15)-a/2>F(1,5)
print('global counting endpoints passed')
