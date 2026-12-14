"""Symbolic identity and rational endpoint checks for the square with h>=4."""
from fractions import Fraction as R
from flint import fmpz_mpoly_ctx
assert __debug__
U,p,q,P,s,F,L=fmpz_mpoly_ctx.get(('U','p','q','P','s','F','L')).gens()
d=2*U-s
E=d*p-2*U
S=q*q+q+1
delta=d*E-L*F
a=L-2*U*(p-1)+E*q
b=L*P-q*s-F*(p-1)
c=F*S-2*U*P-2*q
# Residuals a,b,c vanish in a solution.
err=s*(2*U*P*(q+1)-2*q*q*q)-F**2*q*(p-1)*S
assert (delta*q-2*U*E+d*L)*P*S-err == d*a*P*S-F*q*S*b-s*q*q*c
assert (d*d-2*U*F)*E-d*(d*E-L*F)==F*(d*L-2*U*E)
assert (d*(p**3+p*p+p+1-q)+2*U-E)==d*(p**3+p*p+2*p+1-q)-2*E
print('integer identities verified')
assert 4*1000**4 < 100**7
assert 24<2**5 and 24<3**3 and 24<5**2
assert R(36,1000)<R(1,2) and R(6,1000)<1
assert R(12,100)<1 and R(3,100)<1
assert R(9*24,2000)<3
assert R(25*2,100)<1
# Inequalities valid for 0 < x <= 1/50 by coefficient signs.
# (1+10x)(1-2x)^2 - (1+2x^3) = 6x -36x² +38x³.
assert 6-R(36,50)>0
# (1+25x)(1-3x) - (1+10x)(1+x)^2 = 10x-96x²-10x³.
assert 10-R(96,50)-R(10,2500)>0
assert 2*50>4*5 and 4*100**3==4000000
assert 3*24**2*3**2<4000000
assert R(2)+3*R(9,7)==R(41,7)
assert R(1)+2+2*R(7,5)<R(41,7)
assert R(1)+R(8,3)+R(5,3)<R(41,7)
print('numerical margins passed')
