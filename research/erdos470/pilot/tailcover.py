"""Controls for concentration after prescribing the full small-prime part."""
from fractions import Fraction as Q
from math import gcd,isqrt,prod
from collections import defaultdict
assert __debug__
k=Q(11547,10000)
assert 3*k*k<4 and 6*(k-1)<k
def factors(n):
    d={}
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            d[p]=d.get(p,0)+1
            n//=p
    if n>1:d[n]=1
    return d
def sigma(n):
    return prod((p**(a+1)-1)//(p-1) for p,a in factors(n).items())
def decode(r,exponents):
    n=1
    for a in exponents:
        p=min(factors(r.denominator))
        n*=p**a
        r/=Q(sigma(p**a),p**a)
    assert r==1
    return n
counts=defaultdict(int)
for n in range(3,40001,2):
    f=factors(n)
    r=Q(sigma(n),n)
    if r>=3 or any(Q(sigma(n//p),n//p)>=2 for p in f):continue
    x=r;seq=[]
    while x!=1:
        p=min(factors(x.denominator))
        a=f[p]
        seq.append(a)
        x/=Q(sigma(p**a),p**a)
    assert decode(r,seq)==n
    counts['decoded']+=1
    for V in [3,7,15]:
        if n<V:continue
        if max(p**a for p,a in f.items())>=V**2:
            counts['large']+=1
            continue
        u=1
        for p,a in f.items():
            u*=p**a
            if u>=V:break
        assert V<=u<V**3 and gcd(u,n//u)==1
        counts['middle']+=1
# Determinant control for near ratios on either side of the target.
for w in [1,3,15,105,315]:
    target=Q(2*w,sigma(w))
    for a in range(1,401,2):
        if gcd(a,w)>1:continue
        for P in [16,32,64,128]:
            for H in [1,5,17]:
                z=[p for p in range(P,2*P) if gcd(w*a,p)==1 and
                   abs(Q(sigma(a)*(p+1),a*p)-target)<=Q(H,a*p)]
                if len(z)>1:
                    assert (z[-1]-z[0])*a<=8*H*P
                    counts['prime windows with collisions']+=1
                counts['windows']+=1
print(dict(counts))
# Generalized prime-cost inequality (rational r up to sqrt(3)).
checks=0
for i in range(1,101):
    delta=Q(i,10)
    r=min(Q(1732,1000),1+delta/(1+delta))
    t=(r*r-1)/2
    K=1+(t-(r-1)**2*(1+delta)/delta)/(2+t)
    assert 1<K and 3*K*K<=4 and 6*(K-1)<K
    if delta==1:assert K==Q(22,21)
    for j in range(100):
        B=10
        Y=B*(1+delta)+j
        S=Y-B
        assert Y/r>B
        assert 2*r*Y-(1+r*r)*B==(2+t)*S+t*S-(r-1)**2*Y
        assert 2*r*Y-(1+r*r)*B>=(2+t)*K*S
        checks+=1
print('price comparisons',checks)
