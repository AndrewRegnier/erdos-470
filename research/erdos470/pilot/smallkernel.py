"""Integer controls for smallkernel.md. No analytic or existence claims."""
from math import gcd
from itertools import combinations_with_replacement
from fractions import Fraction as F
from squaremesh import powers, sigma
assert __debug__
t=F(5,14)
w=(4*t-1)/3
assert w==F(1,2)-t==F(1,7)
assert t-w>F(1,7)
assert 1-t-2*w==t
assert F(1,2)-F(9,22)*F(2,9)==F(9,22)
assert F(1,2)-t*F(2,9)==F(53,126)

# All partitions into at most six exact powers on a 1/56 grid.
tests=pair=0
for k in range(1,7):
    for parts in combinations_with_replacement(range(1,15),k):
        a=sum(parts)
        if not 20<a<=28:continue
        tests+=1
        L=a-20
        z=0
        for b in parts:
            if b<=8:z+=b
            if z>=L: break
        if z>=L:
            assert L<=z<=L+8
            assert max(a-z,56-3*(a-z))<=20
        elif any(L<=b<=L+8 for b in parts):
            continue
        else:
            x,y=[b for b in parts if b>8]
            assert x+y>20 and 56-3*x-y<=20
            pair+=1
print('partitions',tests,'two-power cases',pair)

# Use actual signed excess in identities so tests need no odd weird input.
ids=positive=0
for m in range(1,500,2):
    s=sigma(list(powers(m)))
    for q,r in [(3,5),(5,3),(7,11),(13,17)]:
        if gcd(m,q*r)>1:continue
        for a in [2,4,6]:
            for b in [2,4,8]:
                A,B=q**a,r**b
                S,T=(q*A-1)//(q-1),(r*B-1)//(r-1)
                E=s*S*T-2*m*A*B
                h=q*r*s-2*m*(q-1)*(r-1)
                D=q*A+r*B-1
                assert h*S*T==2*m*D+E*q*r
                assert (E*q*r*(r-1)+h*S*q*A)%D==0
                if E>0:
                    assert h>0
                    positive+=1
                ids+=1
print('mixed identities',ids,'positive excess',positive)

checks=0
for i in range(101):
    for j in range(i,101):
        k=100-i-j
        if k<j:continue
        assert 6*(j+k)+j>=F(13,3)*100
        checks+=1
print('ordered triples',checks)
