"""Integer controls for the interval proof, including synthetic large scales."""
from itertools import product
from math import prod
from random import Random
from fractions import Fraction as F
rng=Random(470205)
assert __debug__
def sigma(n):
    return sum(i for i in range(1,n+1) if n%i==0)
def checkseed():
    for a,b in [(4,2),(4,4),(6,4),(6,6)]:
        D=sorted(3**i*5**j for i in range(a+1) for j in range(b+1))[:-1]
        s=0;w=1
        for t in D:
            assert t<=s+2
            w|=w<<t;s+=t
        assert all(w>>t&1 for t in range(0,23,3))
        assert (w>>23)&((1<<(s-45))-1)==(1<<(s-45))-1
    print('seed windows 4')
def simulate(V,p,q,r,e):
    S=2*V-3;L=V+23
    seq=sorted((a+t,b+t) for a,b in [(23,V-26),(V+23,S-23)] for t in [0,p,r,p+r])
    h=L-1
    for a,b in seq:
        if a<=h+1:h=max(h,b)
    W=S+p+r
    assert h>=W-L
    for t in [q,3*p,3*q,3*r]:
        assert W-2*L+1>=t
        W+=t
    for x in [p,q,r]:
        assert W-2*L+1>=6*x
        W+=(V-7)*x
    for x in [r,q,p]:
        assert W-2*L+1>=V*x
        W+=V*x
    Z=prod(t**a for t,a in zip((p,q,r),e))
    layers=[[] for _ in range(sum(e)+1)]
    for i,j,k in product(*(range(a+1) for a in e)):
        layers[i+j+k].append(p**i*q**j*r**k)
    for row in layers[2:]:
        for t in sorted(row):
            assert W-2*L+1>=2*t
            W+=(V-3)*t
        for t in sorted(row,reverse=True):
            if t==Z:continue
            assert W-2*L+1>=V*t
            W+=V*t
    assert W==S*sum(map(sum,layers))-V*Z
def cluster(t,h,e):
    p,q,r=[t+a for a in h]
    s=sum(h);b=sum(h[i]*h[(i+1)%3] for i in range(3))
    f=(t-3)*p*q*r-t*(p-1)*(q-1)*(r-1)
    assert f==-(s+3)*t*t+(1-s-2*b)*t-3*prod(h)
    Z=prod(l**a for l,a in zip((p,q,r),e))
    S=prod(sum(l**i for i in range(a+1)) for l,a in zip((p,q,r),e))
    err=f*Z-(t-3)*(Z*p*q*r-S*(p-1)*(q-1)*(r-1))+3*(p-1)*(q-1)*(r-1)
    assert err==((t-3)*S-t*Z+3)*(p-1)*(q-1)*(r-1)
    assert abs(F(f*Z-err,t*Z)-e.count(2))<F(1,100)
    assert err
checkseed()
for i in range(4000):
    V=10**12+1+2*rng.randrange(10**13)
    p=[V+2,2*V-51,rng.randrange(V+2,2*V-49,2)][i%3]
    r=p+[50,V-51,rng.randrange(50,V-49,2)][i//3%3]
    q=[p+2,r-2,rng.randrange(p+2,r,2)][i//9%3]
    e=tuple(rng.randint(2,9) for _ in range(3))
    simulate(V,p,q,r,e)
    cluster(2*V,sorted(rng.sample(range(-49,200,2),3)),e)
print('synthetic interval schedules 4000, cluster expansions 4000')
