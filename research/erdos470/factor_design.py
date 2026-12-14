"""Exact moving-base split discriminants and their excess-two completions."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt

from flint import fmpz


def prime(n):
    return n > 1 and bool(fmpz(n).is_prime())


def divisors(n):
    ds = [1]
    for q, a in fmpz(n).factor():
        ds = [d*int(q)**i for d in ds for i in range(int(a)+1)]
    return ds


def split_primes(b,s):
    d = 2*b-s
    h = b*(s-2)
    k = 4*b*b*s*s*(s*s+d*(s-2))
    for v in divisors(k):
        w = k//v
        if v > w or (v+w)%2 or (w-v)%(2*d):
            continue
        t = (v+w)//2-d*h-2*b*s*s
        r, rem = divmod(t,d*d)
        if rem or r < 3 or r%2 == 0 or b%r == 0 or not prime(r):
            continue
        delta = (d*r+h)**2 + 4*b*s*s*r
        assert isqrt(delta)**2 == delta
        yield r


def complete(b,s,r,counts):
    limit_coeff = (2*b-s)*r-2*b
    assert limit_coeff != 0
    def accept(R,p,q):
        if q <= p or q%2 == 0 or (b*r)%q == 0 or not prime(q):
            return
        n = b*R*p*q
        assert s*((r*R-1)//(r-1))*(p+1)*(q+1) == 2*n+2
        counts["witnesses"] += 1
        print("witness",n,b,r,R,p,q,flush=True)
    if limit_coeff < 0:
        R = r
        while limit_coeff*R+s > 0:
            m = b*R
            S = s*((r*R-1)//(r-1))
            D = 2*m-S
            for v in divisors(S*S+D*(S-2)):
                w = (S*S+D*(S-2))//v
                p,i = divmod(v+S,D)
                q,j = divmod(w+S,D)
                if not i and not j and p%2 and (b*r)%p and prime(p):
                    accept(R,p,q)
            R *= r
        return
    for p in range(3,2*s*r//limit_coeff+2,2):
        if (b*r)%p == 0 or not prime(p):
            continue
        B = s*(p+1)
        h = limit_coeff*p-s*r
        assert h != 0
        u,v = r*B,B+2*(r-1)
        det = u*B+h*v
        if det == 0:
            continue
        for t in divisors(abs(det)):
            R,rem = divmod(t-B,h)
            if rem or R < r:
                continue
            left = R
            while left%r == 0:
                left //= r
            if left != 1:
                continue
            q,rem = divmod(u*R-v,t)
            if not rem:
                accept(R,p,q)


def run(bound):
    counts = Counter()
    for b in range(3,bound+1,2):
        s = sum(divisors(b))
        if s >= 2*b or gcd(b,s) != 1:
            continue
        counts["bases"] += 1
        for r in split_primes(b,s):
            counts["split pairs"] += 1
            complete(b,s,r,counts)
    print("complete", bound, dict(counts), "open branches", 0)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("base_bound",type=int)
    run(parser.parse_args().base_bound)
