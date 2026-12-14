"""Upper density from capped valuations, pseudoperfect divisors and a rough tail."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod


def primes_to(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def certificates(primes,cutoff):
    """Keep a set of pseudoperfect divisors with explicit checked representations."""
    seeds = {}
    def visit(i,m,divs):
        if any(m%seed == 0 for seed in seeds):
            return
        target = sum(divs)-2*m
        if target >= 0:
            possible = 1
            layers = []
            for d in (d for d in divs if d < m and d <= target):
                layers.append((possible,d))
                possible |= possible << d
                if (possible >> target)&1:
                    break
            if (possible >> target)&1:
                left = target
                use = []
                for old,d in reversed(layers):
                    if not (old >> left)&1:
                        use.append(d)
                        left -= d
                assert left == 0 and len(use)==len(set(use)) and sum(use)==target
                assert all(m%d==0 and 0<d<m for d in use)
                seeds[m] = use
                return
        for j in range(i,len(primes)):
            p = primes[j]
            v = 1
            full = list(divs)
            while m*v*p <= cutoff:
                v *= p
                full += [v*d for d in divs]
                visit(j+1,m*v,full)
    visit(0,1,[1])
    return seeds


def upper(P,K,cutoff,use_smooth=False):
    if P<3 or K<1 or cutoff<1:
        raise ValueError("need P>=3, K>=1 and positive cutoff")
    ps = primes_to(P)
    seeds = certificates(ps[1:],cutoff)
    # Tail Euler product. Primes above 2000 are bounded by every integer above 2000.
    end = max(2000,P)
    tail = F(end+1,end)*prod(F(p*p,p*p-1) for p in primes_to(end) if p>P)-1
    scale = 10**8
    tail = F(-((-tail.numerator*scale)//tail.denominator),scale)
    # For the ordered distinct-prime moments, mu bounds sum_{p>P} 1/p².
    mu_exact = sum((F(1,p*p) for p in primes_to(end) if p>P), F(1,end))
    mu = F(-((-mu_exact.numerator*scale)//mu_exact.denominator),scale)
    @lru_cache(None)
    def distinct_bound(num,div):
        delta = F(2*div-num,2*div)
        bound = F(1)
        while delta > mu:
            bound *= mu/delta
            delta -= F(1,P+1)
        return (bound.numerator*scale+bound.denominator-1)//bound.denominator
    # Accumulate an upward-rounded conditional probability with common denominator.
    den = 2*prod(p**K for p in ps[1:])
    counted = [0,0,0]
    upper_units = 0
    old_units = 0
    def visit(i,m,num,div,weight,small_n,small_s):
        nonlocal upper_units, old_units
        # The completed 61-smooth exclusion covers a nondeficient smooth divisor
        # of the anchor (including if its remaining exponents grow).
        if use_smooth and small_s >= 2*small_n:
            for p in ps[i:]:
                weight *= p**K
            counted[0] += weight
            return
        # All refinements are multiples of the anchor.
        if i == len(ps):
            if any(m%d==0 for d in seeds):
                counted[0] += weight
                return
            if num>=2*div:
                counted[1] += weight
                upper_units += weight*scale
                old_units += weight*scale
                return
            counted[2] += weight
            # The chance of an abundant tail is at most T*num/(2*div-num).
            a = tail.numerator*num*scale
            b = tail.denominator*(2*div-num)
            first = min(scale,(a+b-1)//b)
            old_units += weight*first
            upper_units += weight*min(first,distinct_bound(num,div))
            return
        p = ps[i]
        for e in range(K+1):
            v = p**e
            sigma = (p*v-1)//(p-1)
            n61,s61 = (small_n*v,small_s*sigma) if use_smooth and p<=61 else (small_n,small_s)
            if e==K:
                visit(i+1,m*v,num*p,div*(p-1),weight,n61,s61)
            else:
                w = (p-1)*p**(K-e-1)
                visit(i+1,m*v,num*sigma,div*v,weight*w,n61,s61)
    visit(1,1,1,1,1,1,1)
    assert 2*sum(counted)==den
    U = F(upper_units,den*scale)
    print(f"P={P} K={K} cutoff={cutoff} smooth61={use_smooth} seeds={len(seeds)} certified upper={U}")
    print("upper rounded to millionths", (U.numerator*10**6+U.denominator-1)//U.denominator)
    print("first-moment upper rounded to millionths", (old_units*10**6+den*scale-1)//(den*scale))
    print("positive mass of uncertified boxes with saturated index >=2", F(counted[1],den))
    return U


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("prime_bound",type=int)
    p.add_argument("cap",type=int)
    p.add_argument("certificate_cutoff",type=int)
    p.add_argument("--smooth61",action="store_true",help="also use the checked unrestricted-exponent 61-smooth exclusion")
    args=p.parse_args()
    upper(args.prime_bound,args.cap,args.certificate_cutoff,args.smooth61)
