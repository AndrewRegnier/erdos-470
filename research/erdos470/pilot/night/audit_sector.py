"""Independent sorted-interval union verifier for all small starting prefixes."""
from math import isqrt,prod
from fractions import Fraction as Q
from flint import fmpz
assert __debug__
def check(n):
    # Enumerate actual divisors without using the support factorization.
    ds={d for d in range(1,isqrt(n)+1) if n%d==0}
    ds|={n//d for d in ds}
    ds.remove(n)
    spans=[(0,0)]
    for w in sorted(ds,reverse=True):
        updated=[]
        for a,b in sorted(spans+[(x+w,y+w) for x,y in spans]):
            if updated and a<=updated[-1][1]+1:
                x,y=updated[-1]
                updated[-1]=(x,max(y,b))
            else:updated.append((a,b))
        spans=updated
    T=sum(ds)
    assert T+n==fmpz(n).divisor_sigma(1)
    assert all(x-b<=2 for (_,b),(x,_) in zip(spans,spans[1:]))
    a,b=max(spans,key=lambda v:v[1]-v[0])
    assert b==T-a and 100*(b-a+1)>=74*n
    assert all(any(l<=z<=r for l,r in spans) for z in range(0,a,6))
    return Q(b-a+1,n)
def audit():
    ps=[i for i in range(11,301) if fmpz(i).is_prime()]
    def saturated(chunk):return prod(Q(p,p-1) for p in chunk)
    starts=[]
    for i,p in enumerate(ps):
        if Q(9,5)*saturated(ps[i:i+5])<=2:break
        x=2
        while Q(3*(3**(x+1)-1),5*3**x)*saturated(ps[i:i+5])<=2:x+=1
        if x==2 and p>=17:
            for j in range(i+1,len(ps)):
                r=ps[j]
                if Q(78*p,45*(p-1))*saturated(ps[j:j+4])<=2:break
                starts.append(45*p*r)
            x=3
        starts.append(5*3**x*p)
    assert p==43 and len(starts)==len(set(starts))==22
    bounds=[(check(n),n) for n in starts]
    print(len(starts),'minimum width ratio and prefix',min(bounds))
    return starts
if __name__=='__main__':audit()
