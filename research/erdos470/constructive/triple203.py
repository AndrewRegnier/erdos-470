"""Generate all small (p,q,V) possibilities for an exact 3-prime cutoff."""
from fractions import Fraction as F
from math import isqrt
assert __debug__
def prime(n):return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def possibilities(p):
    def rec(i,D):
        n=max(D);S=sum(D)
        if S>=2*n:return
        # all V divisors above p cost more than p^-1 each if <p², total <6/p
        if sum(p*p for t in D if t>p and t<p*p)>5*p*p:return
        if any(p<d<=p*p//6 for d in D):return
        if i>=p:
            if n>1 and max(d-sum(t for t in D if t<d) for d in D)>2*n-S:return
            yield D
            return
        yield from rec(i+2,D)
        if prime(i):
            A=D.copy();x=i
            while x<p:
                A.extend(t*x for t in D)
                yield from rec(i+2,A)
                x*=i
    for D in rec(3,[1]):
        T=sum(F(1,d) for d in D if d<p)
        if T<=2-F(6,p):continue
        v=F(sum(D),max(D))
        q=p+2
        while True:
            f=(2-F(1,p*q*(q+2)))*(1-F(1,p))*(1-F(1,q))*(1-F(1,q+2))
            if T<=f-(2-f)/p:break
            if prime(q):
                r=q+2
                low=2-max(v,f)
                if sum(F(p,d) for d in D if d>p)<low:yield (p,q,max(D))
            q+=2
if __name__=='__main__':
    rows=[v for p in range(3,152,2) if prime(p) for v in possibilities(p)]
    print(len(rows),rows)
