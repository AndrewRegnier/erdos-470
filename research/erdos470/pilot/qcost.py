"""Lower-bound the size of the square cofactor using forced local exponents."""
from math import prod,isqrt
from functools import cache
from flint import fmpz,fmpz_mod_poly_ctx
import sys
P=10**7+1
B=2048
@cache
def factors(q,b):return tuple(int(r) for r,_ in fmpz((q**(b+1)-1)//(q-1)).factor())
def bound(e,j,a):
    @cache
    def ok(r):
        if r<101:
            return any((j*pow(x,a,r)-e*(x-1))%r==0 and pow(2*(j*sum(x**i for i in range(a+1))-e*x),(r-1)//2,r)!=r-1 for x in range(r))
        X=fmpz_mod_poly_ctx(r).gen()
        T=j*X**a-e*(X-1)
        L=T.gcd(pow(X,r,T)-X)
        if L.degree()==0:return False
        F=2*(j*sum(X**i for i in range(a+1))-e*X)
        return bool((pow(F,(r-1)//2,L)+1)%L)
    top=(2*(P-1))**B;bot=P**B
    for q in primes:
        if not any((j*sum(x**i for i in range(a+1))-e*x)%q==0 for x in range(1,q)):continue
        for b in range(2,50,2):
            w=q**b
            if (q-1)**B*w>=q**B:break
            if w>10**15 or all(ok(r) for r in factors(q,b)):
                top*=(q-1)**B*w;bot*=q**B
                break
        else:raise AssertionError
    return len(str(top//bot))-1
primes=[q for q in range(3,501,2) if fmpz(q).is_prime() and (q-1)**B*q*q<q**B]
assert 500**B*501**2>=501**B
if __name__=='__main__':
    assert __debug__
    for e in map(int,sys.argv[1:]):
        for a in ([2,4,6,8] if e%2 else [3,5,7,9]):
            results=[bound(e,j,a) for j in range(1,102,2)]
            print(e,a,min(results),results.index(min(results))*2+1,results,flush=True)
