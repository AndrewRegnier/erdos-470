"""Exact integer control for starfourier.md, independent of its probability estimates."""
from math import prod
from fractions import Fraction as F
from splitlift import sigma,prime
assert __debug__
m=45
tail=[29,31,37,41,43,47]
Q=prod(tail)
n=m*Q
E=sigma(m)*prod(q+1 for q in tail)-2*n
assert E>0 and all(prime(p) for p in tail)
assert all(sigma(m//p)*prod(q+1 for q in tail)<2*(n//p) for p in (3,5))
assert all((2*n+E)*p<2*n*(p+1) for p in tail)
def sums(coins):
    S={0:()}
    for d in coins:S.update({x+d:v+(d,) for x,v in S.items()})
    return S
def best(S,gap):
    start=prev=0
    lo=hi=0
    for x in sorted(S):
        if x-prev>gap:start=x
        if x-start>hi-lo:lo,hi=start,x
        prev=x
    return lo,hi
digits=[1,3,5,9,15]
bot=sums([p*d for p in tail[3:] for d in digits])
lo,hi=best(bot,1)
print('bottom',lo,hi)
layers=[(bot,1,lo,hi)]
def join(S,f):
    global lo,hi
    a,b=best(S,(hi-lo+1)//f)
    assert b>a
    layers.append((S,f,lo,hi))
    lo+=a*f
    hi+=b*f
for j in [1,2]:join(bot,prod(tail[:j]))
R=prod(tail[:3])
top=sums([R//p*d for p in tail[:3] for d in digits[:3]])
for j in [1,0]:join(top,Q//R//prod(tail[6-j:]))
print('joined',lo,hi,'target',E)
for d in sorted(Q//p*d for p in tail[3:] for d in digits+[m]):
    if hi>=E:break
    join({0:(),d:(d,)},1)
assert lo<=E<=hi
e=E
used=[]
for S,f,a,b in reversed(layers[1:]):
    x=next(x for x in S if a<=e-f*x<=b)
    used.extend(d*f for d in S[x])
    e-=f*x
used.extend(bot[e])
assert len(used)==len(set(used)) and sum(used)==E and all(0<d<n and n%d==0 for d in used)
print('n',n,'interval',lo,hi,'terms',len(used),'distinct proper divisors',sorted(used))
assert F(969,1000)/(2*F(105,100)**2)>F(435,1000)
assert F(435-40,1000)>F(392,1000)
assert min(2*F(4975+70,10000),F(995,1000)*F(1015,1000),F(1005,1000))>F(1001,1000)**2
