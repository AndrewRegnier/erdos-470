"""Check that the compiled filter retains every q allowed by exact bounds."""
from squarepair import candidates
from random import Random
from math import isqrt
from flint import fmpz
rng=Random(470)
def check(lo,hi,n,s,u,v,e):
    got=set(candidates(lo,hi,n,s,u,v,e))
    needed=0
    for q in range(lo,hi+1):
        if not fmpz(q).is_prime():continue
        gap=2*v*(q-1)-u*q
        if gap>0:
            r=(2*v*(q-1)-1)//gap
            if r<=q:continue
            S=s*(q*q+q+1)
            D=2*n*q*q-S
            if D*r*r<S*(r+1)-e:continue
        assert q in got,(lo,hi,q,n,s,u,v,e)
        needed+=1
    return needed,len(got)
if __name__=='__main__':
    assert __debug__
    a=b=c=0
    for j in range(1000):
        x=rng.choice((rng.randrange(5,5000),rng.randrange(10**6,10**9),rng.randrange(10**10,2**35)))
        den=rng.randrange(100,10**20);n=x*den+rng.randrange(den)
        s=2*n-2*den
        v=n*10**12
        u=s*10**12+rng.randrange(10**8)
        lo=x+rng.randrange(x)
        i,k=check(lo,lo+501,n,s,u,v,rng.choice((7,11,67)))
        a+=i;b+=k;c+=502
    print(c,'integers',a,'necessary candidates',b,'returned')
