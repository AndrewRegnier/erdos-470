"""Independent integer filter for two unknown prime powers."""
from pairall import candidates
from random import Random
from flint import fmpz
rng=Random(470)
def check(lo,hi,n,s,u,v,e):
    got=set(candidates(lo,hi,n,s,u,v,e))
    needed=0
    for q in range(lo,hi+1):
        if not fmpz(q).is_prime():continue
        for a in ([2] if e%2 else [1,2]):
            gap=2*v*(q-1)-u*q if a==2 else 2*v*q-u*(q+1)
            if gap>0:
                r=(2*v*(q-1 if a==2 else q)-1)//gap
                if r<=q:continue
                S=s*((q**(a+1)-1)//(q-1))
                D=2*n*q**a-S
                if D*r*r>=S*(r+1)-e:pass
                elif e%2 or D*(r-1)<S-e:continue
            assert q in got,(lo,hi,q,n,s,u,v,e)
            needed+=1
            break
    return needed,len(got)
if __name__=='__main__':
    assert __debug__
    a=b=c=0
    for j in range(2500):
        x=rng.choice((rng.randrange(5,5000),rng.randrange(10**6,10**9),rng.randrange(10**10,2**35)))
        den=rng.randrange(100,10**20);n=x*den+rng.randrange(den)
        s=2*n-2*den
        v=n*10**12
        u=s*10**12+rng.randrange(10**8)
        lo=x+rng.randrange(x)
        i,k=check(lo,lo+501,n,s,u,v,rng.choice((2,22,36,7,11,67)))
        a+=i;b+=k;c+=502
    print(c,'integers',a,'necessary candidates',b,'returned')
