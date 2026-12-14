"""Check the common-factor determinant and local two-tail costs."""
from itertools import combinations,product
from math import gcd,prod,isqrt
from fractions import Fraction
assert __debug__
def factors(n):
    d={}
    for i in range(3,isqrt(n)+1,2):
        while n%i==0:
            n//=i
            d[i]=d.get(i,0)+1
    if n>1:d[n]=1
    return d
def sigma(f):
    return prod((p**(a+1)-1)//(p-1) for p,a in f.items())
def check(n,m):
    f,g=factors(n),factors(m)
    s,t=sigma(f),sigma(g)
    shared=prod(p for p in f if f[p]==g.get(p)==1)
    E,F=s-2*n,t-2*m
    a,b=n//shared,m//shared
    mod=sigma(factors(shared))
    delta=E*b-F*a
    assert delta%mod==0
    if delta==0:
        assert s*m==t*n
    else:
        assert shared*shared<=abs(E)*m+abs(F)*n
    return delta==0,shared>1
odd=[n for n in range(3,60001,2) if sigma(factors(n))>2*n]
hits,common=map(sum,zip(*(check(n,m) for n,m in combinations(odd,2))))
print('abundant pairs',len(odd)*(len(odd)-1)//2,'equal ratios',hits,'nontrivial shared factor',common)
for i,j in product(range(12),repeat=2):
    assert i+j+(i==j==1)>=(i>0 or j>0)+2*(i>0 and j>0)
assert (5*Fraction(113137,100000))**2<32
print('local costs',144,'threshold > 1.13137')
