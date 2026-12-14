"""Exact outside tests by summing divisors of R/b, with no layer formulas."""
from math import prod,lcm,log
from flint import fmpz
assert __debug__
def after(n):
    x=n+1+n%2
    while not fmpz(x).is_probable_prime():x+=2
    assert fmpz(x).is_prime()
    return x
def factors(L):
    v=prod(L)
    a=100*v
    mid=[]
    for _ in range(4):a=after(a);mid.append(a)
    q=after(9*prod(mid)//10);p=after(q)
    return L+mid+[q,p],p*prod(mid[1:])*v
def verify(L):
    f,k=factors(L)
    R=prod(f)
    assert len(set(f))==len(f)
    primes=[3]+f[1:]
    assert all(fmpz(t).is_prime() for t in primes)
    def divisors(n):
        ds=[1]
        for p in primes:
            if n%p:continue
            base=ds[:];h=1
            while n%p==0:
                n//=p;h*=p
                ds.extend(t*h for t in base)
        assert n==1
        return ds
    ds=sorted(divisors(R));S=sum(ds)
    assert S<2*R and k in ds
    W=sum(R//c for c in ds if c>k)
    assert W*k<R
    B=1;pre=0;checked=0
    for b in ds:
        if b>k:break
        pre+=R//b;B=lcm(B,b)
        if b==1:continue
        assert pre+R//b<2*R
        small=divisors(R//b)
        out=W-sum((R//b)//c for c in small if c*b>k)
        assert b*out<=S-b*sum(small)
        checked+=1
    assert B==R
    print(len(L),R.bit_length(),k.bit_length(),checked,round(log(R)/log(k),7),round(k*W/R,8),round((2*R-S)/R,10),flush=True)
L=[9,5,11]
for i in range(8):
    verify(L)
    m=prod(L);D=2*m-13*prod(x+1 for x in L[1:])
    x=after(3*m//D)
    assert x>max(L) and x<2*m
    L.append(x)
print('complete')
