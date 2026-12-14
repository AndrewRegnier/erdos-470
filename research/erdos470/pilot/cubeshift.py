"""Exact cancellation, signs and error bounds for the cube-square exclusion."""
from flint import fmpz_mpoly_ctx
from fractions import Fraction as F
assert __debug__
ctx=fmpz_mpoly_ctx.get(('r','t','z','g','y'))
r,t,z,g,y=ctx.gens()
s=1-(1+r)*t
b=r*s+(r*r-z)*t*t
Z=b*s+r**4*g*t*t*(1-t)
R=s*(1+t+t*t+t**3)*r**2+2*y*(b-r*r*t*t)*t*t
V=(r*r+(2+r)*Z)*R-2*r*(1+r)*b*b
target=r*r*g+(2+r)*r*z*g-2*r*(1+r)
assert V-b*b*target==(r*r+(2+r)*Z)*(R-g*b*b)+(2+r)*g*b*b*(Z-r*z)
assert all(k[1]>=2 for k in V.to_dict())
row=ctx.from_dict({(k[0],0,*k[2:]):v for k,v in V.to_dict().items() if k[1]==2})
assert row==r*r*(r**5*g+2*r**4*g+r**4-r**3-r*r+3*r*z+4*r*y+2*z+4*y)
print('constant, linear and quadratic terms verified')
cap=F(1,100)
eps=F(3,1000)
lo=1-2*cap-eps
assert lo>F(97,100) and lo*(1-2*cap)>F(95,100)
assert 1-2*cap>F(95,100)
assert ((1+cap+cap**2+cap**3)+2*eps)/lo**2 < 2
err=F(0)
for k,v in V.to_dict().items():
    i,j,w,h,c=map(int,k)
    if j<=2:continue
    loss=max(2-i,0)
    assert j>=2+2*loss
    err+=abs(int(v))*2**h*eps**loss*cap**(j-2-2*loss)
assert err<F(7,10)
assert (2+4+1+3+4+2+4+err)/lo**2<24
print('higher terms after scaling at most',err)
assert 24*27<10**5
assert all(8*p**5<10**5*(p-1)**3 for p in range(3,100))
assert 18+8+2+F(27,10)<31
assert 31**2*4<400000 and 31**2<20**3
assert 20**5<4**21
print('endpoints checked')
# Clear denominators in the three normalizations without assuming a solution.
d,E,Lc,Fc,p,q=fmpz_mpoly_ctx.get(('d','E','Lc','Fc','p','q')).gens()
U2=d*p-E
sigma=U2-d
# r² q t² = r s0+(r²-z)t², scaled by d²p²
assert E**2*q-E*sigma*p-E**2+E*Lc == E*(Lc-U2*(p-1)+E*q)
# rz - b s0 - r^4 g t²(1-t), scaled by d³p³
assert E**2*Lc*p**3-E**2*q*sigma-E**2*Fc*(p-1)==E**2*(Lc*p**3-q*sigma-Fc*(p-1))
# g b² - R, scaled by d³p⁴
assert Fc*E**2*q**2-E**2*sigma*(1+p+p**2+p**3)-2*E**2*(q-1)==E**2*(Fc*q**2-sigma*(1+p+p**2+p**3)-2*(q-1))
print('normalization identities passed')
