"""Exact checks of the randomized carry argument. Artificial U digit sets."""
from math import gcd
from collections import Counter
from random import Random
rng=Random(470)
assert __debug__

def check(p,d,E,L):
    s=d*p-E-d
    q,r=divmod((d*p-E)*(p-1)-L,E)
    assert not r and gcd(p,q)==1 and 1<=L<E and E*L<=d*d
    e=s*(p**4+p**3+p**2+p+1)*(q*q+q+1)-(d*p-E)*p**4*q**2
    assert 10*e>9*q*p**3 and e<s*(p**4+p**3+p**2+p+1)
    n=d*p//2
    lo,hi=(p+7)//8,p//4
    b0=lo
    x0=(e-q*b0)%p
    t=(e-x0-q*b0)//p
    b2=(lo+hi)//2
    # Full middle marginal for one fixed b2. Difference array for all carries.
    diff=[0]*(p+1)
    for b1 in range(n):
        top=((t-q*b1-p*q*b2)//(p*p))%p
        start=top-d+2
        if start<0:
            diff[p+start]+=1
            diff[p]-=1
            start=0
        diff[start]+=1
        diff[top+1]-=1
    total=peak=v=0
    for delta in diff[:-1]:
        v+=delta
        peak=max(peak,v)
        total+=v
    assert total==n*(d-1) and peak*p<=50*total
    b1=n//2
    k=d-2
    # Apply the carry before division, including any borrow at zero.
    zs=Counter((t-q*b1-p*q*b-k*p*p)//p**3 for b in range(lo,hi+1))
    assert max(zs.values())*p*d<=27*max(d,E)*(hi-lo+1)
    if q<p*p:
        assert len(zs)==max(zs)-min(zs)+1
        assert all(c>=p*p//q for _,c in list(zs.items())[1:-1])
        assert 10*q*(hi-lo+1)>2000*p*p
    for _ in range(2000):
        b0,b1,b2,k=rng.randint(lo,hi),rng.randrange(n),rng.randint(lo,hi),rng.randrange(d-1)
        x0=(e-q*b0)%p
        t=(e-x0-q*b0)//p
        x1=(t-q*b1)%p
        u=(t-q*b1-x1)//p-q*b2
        x=u%p+p*k
        z,y=divmod((u-x)//p,p)
        assert y==((t-q*b1-p*q*b2)//p**2-k)%p
        assert z==(t-q*b1-p*q*b2-k*p*p)//p**3
        assert all(0<=a<=s for a in (x0,x1,x,y,z,b0,b1,b2))
        assert e==x0+q*b0+p*(x1+q*b1)+p*p*(x+p*y+p*p*z+q*b2)
    print(p,d,E,L,n,total,peak,len(zs))

for d,E,L in [(5,3,1),(5,19,1),(9,79,1),(13,5,1),(15,11,2),(21,5,1)]:
    for p in range(1000*(d*d+E*E)+1,1000*(d*d+E*E)+100000,2):
        q,r=divmod((d*p-E)*(p-1)-L,E)
        if not r and gcd(p,q)==1:
            check(p,d,E,L)
            break
    else: raise AssertionError((d,E,L))
