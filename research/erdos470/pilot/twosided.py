"""Finite arithmetic controls for twosided.md."""
from math import prod, gcd
from fractions import Fraction as F
from crossmesh import factor, s, v, step
assert __debug__

def logbounds(x):
    t=(x-1)/(x+1)
    a=2*sum(t**j/j for j in range(1,60,2))
    e=2*abs(t)**61/(61*(1-t*t))
    return a-e,a+e

lo,hi=logbounds(F(2))
z=F(9,25)
rate=1-z/(2-z)+F(3,10)*logbounds(z)[0]
assert rate>F(47,100)
assert F(144,100)*hi<1
assert F(3,10)*lo>F(207,1000)
assert F(113,100)*lo>F(78,100)
assert F(47,100)+F(78,200)-F(14,20)>F(1,10)
assert F(14,10)*F(3,20)>F(2,10)
print('rate lower bound',float(rate),'log 2 lower bound',float(lo))

def nu(x):return (x&-x).bit_length()-1
cases=mods=0
for n in range(3,120000,2):
    ps=list(factor(n))
    linear=[(p,1) for p,a in ps if a==1]
    H=n//v(linear)
    if H**2>=n:continue
    p,_,w,R,A=step(linear,lambda x:(x*H)**2>=n)
    V=H*R*w
    W=H*A
    t=n//V
    u=n//W
    assert V*t==W*u and t*w==u*p
    assert V*W*t*u==n*n
    assert (t*W)*w==n*p
    assert sum(1 for q,a in factor(u) if q>p)<=nu(s(list(factor(t))))
    assert nu(s(list(factor(u))))==nu(s(list(factor(t))))-nu(p+1)+nu(s(list(factor(w))))
    cases+=1
    E=s(ps)-2*n
    for d in [V,W,t,u]:
        S=s(list(factor(d)))
        b=nu(s(list(factor(n//d))))
        modulus=S*(2**b)
        assert (2*n+E)%modulus==0
        if gcd(n,s(ps))==1:
            assert gcd(2*d,modulus)<=2
            mods+=1
print('crossings',cases,'coprime moduli',mods)
