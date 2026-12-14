"""Rational boundary checks and independent finite factor-selection controls."""
from fractions import Fraction as F
from math import prod, gcd
from squaremesh import powers, sigma
assert __debug__
theta=F(349,1152)
b0=theta-F(3,16)
w=(4*theta-1)/3
assert b0>F(3,40)
assert F(3,40)+F(3,16)<theta
assert F(1,2)-F(7,2)*b0<theta and F(1,6)<theta
for b in (b0,1-2*theta):
    a=(1-b)/2
    L=a-theta
    assert (a+theta-b)/3==L+w
    assert L<2*w and theta/2>L
    assert L-w<2*b/3
    assert 3*(L-w-b/2)<=2*b/7
    assert w+(L+w-w)/2>L
print('exponent',theta,'cut',b0,'width',w)

# Checks on a scale grid. Entries are exponents in units of 1/1000.
# The final digit is the base exponent of a single. In the repeated
# case its full power is smaller than w by the separate pair argument.
checks=bad=0
for i in range(116,396):
    b=F(i,1000)
    L=(1-b)/2-theta
    for j in range(1,int(1000*L)+1):
        x=F(j,1000)
        s=min(x,b)/2
        checks+=1
        if x-s>w:
            assert x>b
            for t in (s,x-w):
                assert 2*t-b<t/2
                assert b-10*t/7>=3*(x-w-t)
            bad+=1
print('scale pairs',checks,'overshoots',bad)

# Enumerate every unitary subproduct in binary order, checking the
# jump and the index estimate on deficient odd squares.
binary=indices=0
for m in range(3,30000,2):
    ps=list(powers(m))
    sig=sigma([(q,2*j) for q,j in ps])
    if sig>=2*m*m:continue
    prev=1
    for mask in range(1,1<<len(ps)):
        i=(mask&-mask).bit_length()-1
        q,j=ps[i]
        W=prod(t**e for t,e in ps[:i])
        V=prod(t**e for k,(t,e) in enumerate(ps) if mask>>k&1)
        assert prev*q**j==V*W and (m//V)%W==0
        prev=V
        binary+=1
        if j==1:
            S=sigma([(t,2*e) for t,e in ps[:i]])
            assert 1<=2*W*W-S
            assert F(2*W*W-S,W*W)<=F(2*m*m-sig,m*m)+F(2*(len(ps)-i),q)
            indices+=1
print('binary jumps',binary,'index bounds',indices)

# Directly compare modular filtering and product progression recovery.
progressions=0
primes=[t for t in range(3,90,2) if list(powers(t))==[(t,1)]]
for u in range(3,90,2):
    S=sigma([(q,2*j) for q,j in powers(u)])
    if gcd(u,S)>1:continue
    pool={p*v*v for p in primes for v in range(1,30,2)}
    a=-pow(u*u,-1,S)%S
    assert {n for n in pool if (u*u*n+1)%S==0}==pool.intersection(range(a,max(pool)+1,S))
    progressions+=1
print('progressions',progressions)
