"""Small direct examples of the critical crossing. No asymptotic inference."""
from math import prod
from functools import cache
from flint import fmpz
def divisors(n):
    ds=[1]
    for p,a in fmpz(n).factor():
        ds=[d*int(p)**i for d in ds for i in range(a+1)]
    return sorted(ds)
@cache
def pseudo(n):
    ds=divisors(n)[:-1]
    if sum(ds)<n:return False
    b=1
    for d in ds:
        b|=b<<d
        if b>>n&1:return True
    return False
def trial(w,X):
    m=w
    assert not pseudo(m)
    for p in range(X+1,5000):
        if w%p and fmpz(p).is_prime():
            m*=p
            if m>3000000:return None
            if pseudo(m):
                return m,all(not pseudo(m//int(q)) for q,_ in fmpz(m).factor())
if __name__=='__main__':
    assert __debug__
    for w in (1,9,70):
        seen={}
        for x in range(2,230):
            z=trial(w,x)
            if z:seen.setdefault(z,x)
        print(w,[(x,m,b) for (m,b),x in seen.items()])
