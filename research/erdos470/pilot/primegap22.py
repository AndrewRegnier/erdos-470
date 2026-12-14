"""Exact endpoints of the prime-kernel estimates and parity checks."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from productwindow import sigma,prime
assert __debug__
w=F(8,27)
b=1+w
c=2+3*w
assert c==F(26,9)
assert 1+2/c==F(22,13)
assert (1-2/(c+2))*F(35,26)+1/(c+2)==1
assert (1-2/(c+2))/2==F(13,44)
assert 3*F(24,25)<c and F(24,25)+w/6>1
# If z<1+x/2 and x<=z/2, then x<2/3.
assert 3*(1+F(2,3)/2-b)==F(2,3)/6
assert 3*(1-b)<0
assert 4*w>1 and 5*b/4>F(1,1) and 5*w>1
assert 3*b/4>F(97,100)
# Worst z from k singles is (1+1/k)*(1-a). k>=4 cannot jump.
assert F(5,4)<b
for k in (2,3):
    end=1-b*F(k,k+1)
    for lo,hi,n in [(F(0),F(1,25),3),(F(1,25),F(9,100),2),(F(9,100),end,1)]:
        if lo>end:continue
        for a in (lo,min(hi,end)):
            gap=w+a
            assert 2**n*a<gap
            saving=n*gap-(2**(n+1)-2)*a
            loss=3*(F(k+1,k)*(1-a)-b)
            assert saving>=loss
print('pair, triple and quadruple inequalities passed')
ps=[q for q in range(3,50,2) if prime(q)]
count=0
for v in range(1,202,2):
    s=sigma(v*v)
    for n in range(3):
        for tail in combinations(ps,n):
            if any(v%q==0 for q in tail):continue
            den=v*v*prod(q-1 for q in tail)
            num=s*prod(tail)
            assert (2*den-num)%2 and abs(2*den-num)>=1
            count+=1
print('saturation tests',count)
