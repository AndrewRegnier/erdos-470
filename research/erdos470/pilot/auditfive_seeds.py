"""Independent descending interval unions for both 5-power seed families."""
from fractions import Fraction as F
from math import isqrt, prod
from flint import fmpz
import fiveeven

def proper(n):
    ds=set()
    for i in range(1,isqrt(n)+1):
        if n%i==0:ds.update((i,n//i))
    return ds-{n}

def intervals(ds):
    parts=[(0,0)]
    for x in sorted(ds,reverse=True):
        out=[]
        for a,b in sorted(parts+[(a+x,b+x) for a,b in parts]):
            if out and a<=out[-1][1]+1:
                out[-1]=(out[-1][0],max(out[-1][1],b))
            else:
                out.append((a,b))
        parts=out
    return parts

def audit():
    assert __debug__
    primes=[p for p in range(11,111) if fmpz(p).is_prime()]
    cutoff=next(i for i in range(len(primes)-4)
                if 15*prod(primes[i:i+5])<16*prod(x-1 for x in primes[i:i+5]))
    assert primes[cutoff]==71
    even=dict(fiveeven.starts())
    assert list(even)==primes[:cutoff]
    for b,w in ((2,F(78,100)),(3,F(82,100))):
        widths=[];missing={}
        for p in primes[:cutoff]:
            n=9*5**b*p
            ds=proper(n)
            parts=intervals(ds)
            assert max(x[0]-y[1] for x,y in zip(parts[1:],parts))==2
            c,h=next((x,y) for x,y in parts if 2*x<=sum(ds)<=2*y)
            assert h+c==sum(ds) and h-c+1>=w*n
            widths.append(F(h-c+1,n))
            holes=tuple(a for a in range(1,c) if not any(x<=a<=y for x,y in parts))
            if b==2:assert holes==even[p]
            else:
                holes=tuple(a for a in holes if a%6==0)
                assert not holes or (holes==(36,) and p>=29)
            missing[p]=holes
            for q in (3,5,p):
                extra=proper(n*q)-ds
                z=n
                while z%q==0:z//=q
                assert extra=={n}|{d*(n*q//z) for d in proper(z)}
                assert 3*sum(extra)>=n*q
                room=w*n
                for x in sorted(extra):
                    assert x<=room
                    room+=x
        print(b,min(widths),missing)
if __name__=='__main__':audit()
