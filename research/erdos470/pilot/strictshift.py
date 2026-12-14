"""Rational margins and exact checks for strictshift.md."""
from fractions import Fraction as F
assert __debug__
# Bounds for |L-(p+1)E| at q>100 U^(4/3), p<2 U^(2/5).
# L/q, 2UE/dq, 2Up/(qS), 2pq/P, B/d, E²/d
terms=[F(12,100**2),F(8,100**2),F(4,100**3),F(4,50**3),
       F(216*4,100**3),F(16,100**2)]
assert sum(terms)<1
print('rounding error at most',sum(terms))
assert 24<2**5 and 12<50**6
assert 3*10**3<55**2
assert F(4,3)*2/(1+F(4,3)*2)==F(8,11)
assert F(7,5)*2/(1+F(7,5)*2)==F(14,19)
assert 100**3<4**11 and 55**5<3**19
# Validate the comparison using synthetic inputs, not divisor-sum solutions.
n=0
for U in range(1,70,2):
 for p in range(3,45,2):
    for d in range(1,U+1):
        E=d*p-2*U
        if E<=0: continue
        s=2*U-d
        L=(p+1)*E
        q=F(2*U*(p-1)-L,E)
        if E*q<=d+E: continue
        P=p**5
        S=q*q+q+1
        A=2*s*(U*(q+1)-q**3/P)/S
        assert A/d<2*U*(F(p-1)-F(E,d))/q
        assert 2*U*(F(p-1)-F(E,d))/q-E==(1+F(E,d))*E/q
        assert (1+F(E,d))*E/q<F(E*E,d)
        n+=1
print('strict comparisons',n)
