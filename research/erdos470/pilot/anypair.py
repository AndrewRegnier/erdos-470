"""Exact checks for the missing pairs of exponents in the excess-two bound."""
from flint import fmpz_mpoly_ctx
from fractions import Fraction as R
assert __debug__
U,s,p,q,F,K=fmpz_mpoly_ctx.get(('U','s','p','q','F','K')).gens()
d=2*U-s
E=d*p-2*U
def geom(k):return sum(p**i for i in range(k+1))
for h in range(1,101):
    D=2*U*p**h-s*geom(h)
    assert D==E*geom(h-1)+d
    assert D*(p-1)==E*p**h+s
    assert (q+1)*D-2*U*p**h+2==-(s*geom(h)*(q+1)-2*U*p**h*q-2)
    assert (2*U*(p-1)-E*(q+1))*D-2*(U*s+E)==-E*((q+1)*D-2*U*p**h+2)
    if h==3:
        assert (d*d-2*K*E)*p*p-(2*U*d+4*U*E+E*E-2*E+2*K*(E*(p+1)+d))==2*(U*s+E-K*D)
print('linear companion identities',100)
D=E*(p+1)+d
Z=2*(U-d)*F-E*E
W=(E+d)**2+(2-F)*(E+d)+F*F
assert D==2*U*p*p-s*geom(2)
assert (F*(q*q+q+1)-2*U*p*p-2*q)==(F-2*U*p*p+D*q)*(q*q+q+1)+(s*geom(2)*(q*q+q+1)-2*U*p*p*q*q-2)*q
assert F*(q*q+q+1)-2*U*p*p-2*q==(F-2*U*p*p+D*q)+q*(F*(q+1)-D-2)
assert (p*p+2*p)*Z-p*E*(2*d+2-3*F)+4*d*F*p-W==2*U*p*p*F-D*D-(2-F)*D-F*F
print('double-square cancellation passed')
assert 2*U*p*p*F-D*D-(2-F)*D-F*F==F*(2*U*p*p-F-D*q)+D*(F*(q+1)-D-2)
assert R(3,250**2)<R(1,2)
assert R(6,400)<R(1,2)-R(1,20)
assert 4*R(9,250)+5*(R(2,250)+R(9,8000))<R(1,5)
assert R(12,1000)+R(6,250)+R(18*16,250**3)<1
for u in (1,3):
    for x in (1,3):
        for y in (1,3):
            assert (2*u*x*x+2*y)%4==0 and (y*y+y+1)%2
            assert (2*(2*u)+2)%4==2
print('residual identity, numerical margins and odd residues passed')
