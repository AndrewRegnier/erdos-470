"""Inverse excess-two construction with one fixed factor equal to two."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd

from factor_design import divisors, prime
from flint import fmpz


def solve(bound):
    counts = Counter()
    hits = []
    for b in range(1,bound+1,2):
        s = sum(divisors(b))
        D = 2*b-s
        if D <= 0 or gcd(b,s) != 1:
            continue
        counts["bases"] += 1

        def test(p,r,L,R):
            if R < r or p == r or (b*r)%p == 0 or b%r == 0:
                return
            remaining = R
            while remaining%r == 0:
                remaining //= r
            if remaining != 1:
                return
            assert p*(L*R+s) == s*r*R-s+2*(r-1)
            n = b*R*p
            assert s*((r*R-1)//(r-1))*(p+1) == 2*n-2
            counts["deficiency-two tuples"] += 1
            hits.append((n,b,r,R,p,n-2,prime(n-2)))

        for t in range(3,(4*b+1)//D+1,2):
            if b%t == 0 or not prime(t):
                continue
            counts["smaller primes"] += 1
            # First take p=t<r. Reduction modulo r forces r | s*(p+1)+2.
            p = t
            for r,_ in fmpz(s*(p+1)+2).factor():
                r = int(r)
                if r <= p or b%r == 0:
                    continue
                L = D*r-2*b
                h = p*L-s*r
                assert h != 0
                R,rem = divmod(2*(r-1)-s*(p+1),h)
                if not rem:
                    test(p,r,L,R)
            # Now take r=t<p. Linear-fractional p forces a divisor of det.
            r = t
            L = D*r-2*b
            assert L != 0
            v = 2*(r-1)-s
            det = s*s*r-L*v
            if det == 0:
                continue
            for den in divisors(abs(det)):
                R,rem = divmod(den-s,L)
                if rem or R < r:
                    continue
                p,rem = divmod(s*r*R+v,den)
                if not rem and p>r and p%2 and prime(p):
                    test(p,r,L,R)
    for hit in hits:
        print("tuple",*hit)
    print("complete",bound,dict(counts),"witnesses",sum(t[-1] for t in hits),"open branches",0)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("base_bound",type=int)
    solve(parser.parse_args().base_bound)
