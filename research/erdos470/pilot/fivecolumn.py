"""Exact inequalities and determinant controls for fivecolumn.md."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod
assert __debug__
w=F(27,100)
b=1+w
c=2+3*w
assert 1+2/c==F(481,281)
assert (1-2/(c+2))*(1+1/c)+1/(c+2)==1
assert (1-2/(c+2))/2==F(281,962)
assert b>F(5,4) and c>3*F(6,7)
xmin=w/(F(1,2)-F(1,18))
ymax=1-xmin/2
assert xmin==F(243,400) and 4*ymax<c
assert F(17,5)*ymax<c
assert F(4,5)*b>1 and F(4,5)/18>F(1,30)
print('pair bounds',xmin,ymax,'third derivative slack',c-4*ymax)
for k in (2,3):
    end=1-b*k/(k+1)
    assert end<w
    for lo,hi,n in [(0,F(38,1000),3),(F(38,1000),F(85,1000),2),(F(85,1000),end,1)]:
        if lo>end:continue
        for a in (lo,min(hi,end)):
            g=w+a
            assert 2**n*a<g
            saving=n*g-(2**n-2)*a
            loss=3*(F(k+1,k)*(1-a)-b)
            assert saving>loss
print('all crossing endpoints passed')

def det(rows):
    n=len(rows)
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(n),2))*
               prod(rows[i][p[i]] for i in range(n)) for p in permutations(range(n)))

def row(x,y):
    return 1,x,y,x*x,x*y

tests=0
for X in range(2,13):
    for Y in range(1,X+1):
        for shift in range(5):
            pts=[(X+i,Y+(i+shift)**3%17) for i in range(5)]
            raw=det([row(x,y) for x,y in pts])
            scaled=det([row(F(x-X,X),F((y-Y)*X,Y*Y)) for x,y in pts])
            assert raw==scaled*X**2*Y**4
            tests+=1
print('determinant rescalings',tests)
tests=0
for A in range(-2,3):
    for B in (-2,-1,1,2):
        for C,D,E in permutations(range(-3,4),3):
            K=C*B*B-D*A*B+E*A*A
            for x in range(1,21):
                h=A+B*x
                if h and (C+D*x+E*x*x)%h==0:
                    assert K%h==0
                    tests+=1
print('linear denominator checks',tests)
