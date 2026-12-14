"""Finite exact checks for uniformflip.md. No prime asymptotic is tested."""
from fractions import Fraction as F
from math import isqrt,prod
from bisect import bisect_right
assert __debug__
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
def sums(ds):
    I=[(0,0)]
    for d in sorted(ds):
        out=[]
        for a,b in sorted(I+[(a+d,b+d) for a,b in I]):
            if out and a<=out[-1][1]+1:
                out[-1]=(out[-1][0],max(out[-1][1],b))
            else: out.append((a,b))
        I=out
    return I
def gap(n):
    return n-max(min(b,n) for a,b in sums(divisors(n)[:-1]) if a<=n)
def threshold(w):
    s=sum(divisors(w))
    return 1+F(gap(w),s)
def check(w,rs,P):
    assert rs==sorted(set(rs)) and all(prime(r) and w%r for r in rs) and max(rs)<P
    h=prod(rs)
    I=F(prod(r+1 for r in rs),h)
    t=threshold(w)
    delta=t/I-1
    assert 0<delta*P<F(1,2)
    assert all(I*(1+F(1,P))<threshold(u) for u in divisors(w) if u<w)
    ds=divisors(w)
    for r in rs: ds+=[r*d for d in ds]
    m=w*h
    assert max(ds)==m and sum(ds)==sum(divisors(w))*I*h
    D=gap(w)*h-sum(divisors(w))*(I-1)*h
    assert D.denominator==1 and D>0
    D=int(D)
    assert m-max(min(b,m) for a,b in sums(ds[:-1]) if a<=m)==D
    assert F(sum(ds),rs[-1]*(rs[-1]+1))<D
    Z=sums(ds)
    primes=[p for p in range(P,2*P+1) if prime(p)]
    assert any(a<=D*P and 2*D*P<=b for a,b in Z)
    starts=[a for a,b in Z]
    for p in primes:
        assert all(I*(1+F(1,p))/(1+F(1,r))<t for r in rs)
        assert D*p<=Z[bisect_right(starts,D*p)-1][1]
    print(w,rs,P,m,D,len(primes),P+1)
    return True
if __name__=='__main__':
    assert check(1,[3,5,7,11,389],1200)
    assert check(70,[149,4327],6000)

def scalecheck():
    # Backward affine steps for a model set of exact log scales.
    lam=F(59,40)
    C=40
    start=1000
    for k in range(1,201):
        y=10000*2**k
        after=[F(y)]
        while after[-1]>=F(135,100)*lam*start:
            after.append(C+(after[-1]-C)/lam)
        assert F(135,100)*start<after[-1]<F(135,100)*lam*start
        # A rational intermediate scale inside the same feasible range.
        mid=F(7,5)*start if after[-1]>F(17,10)*start else F(6,5)*start
        u=[start,mid]+after[::-1]
        for a,b in zip(u,u[1:]):
            assert b>F(11,10)*a and 2*a-b>=F(525,1000)*a+(lam-1)*C
        A=sum(u[:-1])
        assert sum(2*a-b for a,b in zip(u,u[1:]))==A+start-y
        assert abs(A-y/(lam-1))<=10*start+C*len(u)
    print('exact scale sequences',k)
if __name__=='__main__': scalecheck()
