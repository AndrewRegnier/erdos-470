"""Finite arithmetic controls for cubeaggregate.md."""
from math import prod, gcd
from itertools import combinations_with_replacement
from squaremesh import powers,sigma
assert __debug__
# Normalize all scales in units of 1/72. A single small block aggregate
# substitutes for the list of blocks of size <=8 after their sum is tested.
good=two=paths=0
for a in range(25,33):
    L=a-24
    for v in range(a+1):
        for k in range(4):
            for blocks in combinations_with_replacement(range(9,19),k):
                if v+sum(blocks)!=a:continue
                if v>=L or any(L<=b<=L+8 for b in blocks):
                    # All possible first hits of a product scale in the window.
                    assert all(max(a-z,72-3*(a-z))<=24 for z in range(L,L+9))
                    good+=1
                    continue
                assert len(blocks)==2
                x,y=blocks
                s=x+y
                assert s>24 and y<16 and x>8 and y<2*x
                for t in range(73-2*s):
                    for base in range(x+1):
                        if base>=2*(s-24):
                            assert 2*max(t,s)-base<=48
                        else:
                            assert base+t+y-2*x<=24
                        paths+=1
                two+=1
print('window',good,'two blocks',two,'pair endpoints',paths)
# Each successive linear-prime binary jump is bounded by J times
# a logarithmic factor on deficient values close to two.
jump=short=0
for n in range(3,100000,2):
    ps=list(powers(n))
    s=sigma(ps)
    if not n*3<=2*s<4*n:continue
    P=2*n//(2*n-s)
    J=prod(p**a for p,a in ps if a>1)
    linear=[p for p,a in ps if a==1 and p<P]
    D=prod(linear)
    assert n>=P/2
    if D**2<P:
        assert J*D*2*(1+len(ps))>=P
        short+=1
        continue
    lo=1
    for mask in range(1,1<<len(linear)):
        hi=prod(p for i,p in enumerate(linear) if mask>>i&1)
        if hi*hi>=P:break
        lo=hi
    q=linear[(mask&-mask).bit_length()-1]
    w=prod(p for p in linear if p<q)
    assert hi*w==lo*q
    assert q<P
    assert q<=2*(len(ps)+1)*J*w
    assert min(P,hi*lo)**2<=lo**2*P*2*(len(ps)+1)*J
    jump+=1
print('prefix transitions',jump,'short linear parts',short)
# Check J and the resultant divisibility in both orders on direct sums.
pairs=positive=0
for m in range(1,1001,2):
    sm=sigma(list(powers(m)))
    for q,r in [(3,5),(5,3),(7,11),(11,7),(13,17),(17,13)]:
        if gcd(m,q*r)>1:continue
        for i in (2,4,6):
            for j in (2,4,8):
                A,B=q**i,r**j
                S,T=(q*A-1)//(q-1),(r*B-1)//(r-1)
                E=sm*S*T-2*m*A*B
                J=q*r*sm-2*m*(q-1)*(r-1)
                assert J*S*T==2*m*(r*B+q*A-1)+E*q*r
                assert (E*q*r*(r-1)+J*S*q*A)%(r*B+q*A-1)==0
                if E>0:
                    assert J>0
                    positive+=1
                pairs+=1
print('ordered power checks',pairs,'positive excess',positive)
# h grid in 1/144 units. Test each endpoint of the small-h choice.
from fractions import Fraction as F
small=0
for i in range(17):
    h=F(i,144)
    a=(1-h)/2
    L=(a-F(1,3))/2
    U=F(1,3)-h
    assert 2*U>=a and a-F(1,4)>L and 2*L<=U
    for z in (L,2*L,U):
        assert max(h+z,a-2*z)<=F(1,3)
        small+=1
print('small H endpoints',small)
# Compare counts of realized M with the rational spacing bound in
# sampled bins, using actual reduced ratios and gcd one.
from collections import defaultdict
bins=defaultdict(set)
for M in range(3,50000,2):
    ps=list(powers(M))
    S=sigma(ps)
    if gcd(M,S)!=1 or S>=2*M:continue
    for P in (4,8,16,32,64,256):
        if P*(2*M-S)>8*M:continue
        eligible=[p for p,a in ps if a==1 and p<P]
        A=1
        for p in eligible:
            A*=p
            bins[P,M//A,A.bit_length()-1].add(A)
assert bins
for (P,R,i),values in bins.items():
    assert len(values)<=1+32*4**i//P
print('rational spacing bins',len(bins),'non-singleton',sum(len(v)>1 for v in bins.values()))
