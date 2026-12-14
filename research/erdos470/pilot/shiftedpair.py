"""Finite algebra checks for shiftedpair.md, using exact rationals."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod
assert __debug__

def det(rows):
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))*
               prod(rows[i][p[i]] for i in range(4)) for p in permutations(range(4)))

def row(r,q):
    return 1,r,q,r*q

def hyperbola(r0,q0,r):
    return 1/(1/(r0-F(1,2))+1/(q0-F(1,2))-1/(r-F(1,2)))+F(1,2)

# Formal expansion of log(1+x+x^2) through degree 6
from math import comb
coeff=[sum(F((-1)**(i+1)*comb(i,j-i),i) for i in range(1,j+1) if j<=2*i)
       for j in range(1,7)]
assert coeff[:3]==[1,F(1,2),F(-2,3)]
assert coeff[2]-F(1,4)==-F(11,12)
print('log series',coeff)
tests=0
for R in range(4,30):
    for Q in range(3,R+1):
        pts=[(r,hyperbola(R,Q,r)) for r in range(R,R+4)]
        assert det([row(*pt) for pt in pts])==0
        for shift in range(4):
            obs=[(r,q+F((r+shift)**3%7,100)) for r,q in pts]
            d=det([row(*pt) for pt in obs])
            assert d==Q**4*det([row(F(r-R,R),(q-Q)*R/Q**2) for r,q in obs])
            tests+=1
print('shifted and perturbed determinants',tests)
tests=0
for A,B,C,D in product(range(-3,4),repeat=4):
    if not D:continue
    for r in range(1,21):
        if C+D*r and (A+B*r)%(C+D*r)==0:
            q=-(A+B*r)//(C+D*r)
            assert (D*r+C)*(D*q+B)==B*C-A*D
            tests+=1
print('factorizations',tests)
w=F(1,5)
c=2+3*w
assert 1+2/c==F(23,13) and c/(2*c+4)==F(13,46)
assert 3*F(6,7)<c
# k=1, x<=y, x+y>=1+w, y<=6/7
for x,y in [(1+w-F(6,7),F(6,7)),((1+w)/2,(1+w)/2),(F(6,7),F(6,7))]:
    for loss in [x/3,(4*x+y-c)/3]:
        assert x+y+x/6-loss>1
# k=2, w+a<=x<=(1-a)/2, y=1-a-x
for a,x in [(0,w),(0,F(1,2)),(w,2*w)]:
    y=1-a-x
    assert 3*y<c and 4*x+y<c and w>x/3
# k=3 and k=4 use the two saturation ranges
for k in (3,4):
    end=1-(1+w)*F(k,k+1)
    for lo,hi,n in [(0,F(1,20),2),(F(1,20),end,1)]:
        if lo>end:continue
        for a in [lo,min(hi,end)]:
            g=w+a
            assert 2**n*a<g
            assert n*g-(2**n-2)*a>=3*(F(k+1,k)*(1-a)-1-w)
print('affine endpoints passed')
