"""Exact polynomial and endpoint checks for two repeated powers."""
from flint import fmpz_mpoly_ctx
from fractions import Fraction as R
assert __debug__
ctx=fmpz_mpoly_ctx.get(('U','s','p','q','P','Q','B','S'))
U,s,p,q,P,Q,B,S=ctx.gens()
d=2*U-s
C=d*q-2*U
E=d*p-2*U
L=2*U*(p+q-1)-d*p*q
assert L==2*U*(q-1)-C*p==2*U*(p-1)-E*q
assert C*E+d*L==2*U*s
# Quotient relations modulo the target equation and both geometric sums.
def geom(t,k):return sum(t**i for i in range(k+1))
checked=0
for h in range(3,15):
    for a in range(2,15):
        b=geom(p,h)
        t=geom(q,a)
        residual=s*b*t-2*U*p**h*q**a-2
        J=2*U*q**a*(1-p)+s*t*p
        F=2*U*p**h*(1-q)+s*b*q
        assert J*b-2*U*q**a-2*p==p*residual
        assert F*t-2*U*p**h-2*q==q*residual
        assert J*p**h-s*t-2*(p-1)==(p-1)*residual
        assert F*q**a-s*b-2*(q-1)==(q-1)*residual
        assert L*q**a-p*s-J*(q-1)==0
        assert L*p**h-q*s-F*(p-1)==0
        assert F==L*geom(p,h-1)-C
        assert L*(E*geom(p,h-1)+d)==2*U*s+E*F
        assert (p-1)*(2*U*p**h-s*b)==E*p**h+s
        if h==3:
            assert (d*d-L*E)*p*p==2*U*d+4*U*E+E*E+L*d-E*F+L*E*(p+1)
        checked+=1
print('power pairs',checked)
assert 2**3*R(3,10000)<R(1,4)**3
assert R(3,1)/(1-R(1,4))==4
assert 10**3<100**2
assert 4*2**4<10**3 and 4*2**5<4**4
assert R(18,125)+R(8,50)+R(4,100)+R(27,3125)<1
assert 10**3<2**13 and 10<2**4
print('rational inequalities passed')
