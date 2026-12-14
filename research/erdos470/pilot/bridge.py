"""Replay the seed and the rational inequalities in bridge.md. Run with python3 -B."""
from fractions import Fraction as F
from math import comb, gcd, isqrt, prod
import json
from pathlib import Path
from rank import FACTORS, L, require, verify


def check():
    seed = verify()
    m = prod(p**a for p, a in FACTORS)
    s = prod((p**(a+1)-1)//(p-1) for p, a in FACTORS)
    h = gcd(2*m, s)
    require(L == 19 and seed['insertion_gap'] == 3 and s % (4*h) == 0, 'seed')
    require(m > 10**43 and m > 10**6*h and h > 10**20, 'size')
    require(1000*s >= 1999*m and h == 4426397269208420140782, 'index')
    # Uniform bounds in units of the current prefix M.
    w, lo, hi = F(998,1000), F(33,100), F(199,100)
    require(F(999,1000)-37*F(1,m) > w and w/3 > lo, 'width')
    require(w + lo > 1 and w + lo + 1 > hi, 'regular batch')
    require(1024*lo-4 > 4*hi and hi**2 < 13*lo, 'single and composite')
    require(min(64/hi, F(960,13))*F(999,1000)-4 > 3, 'composite layers')
    require(hi-w < w and hi + F(38,m) < 1+w, 'fixed cardinality')
    require(F(9,5)/w < 2 and 1024/lo + F(9*h,10)/hi < F(h,2), 'batch forced')
    require(F(95,1000)/w + (F(9,10)-F(95,1000))/hi < F(1,2), 'large batch')
    require(F(95,1000)*F(42,43) > F(9,100) and (w*10)**43 > 10**42,
            'size exponent')
    # Pair the first and last entries of the wheel lower bounds.
    require(sum(gcd(i,210) == 1 for i in range(210)) == 48, 'wheel')
    require(F(210,48) >= F(17,4) and
            F(17,4)*(h//2-1)-2*(h+247) > F(h,10), 'paired offsets')
    require(F(17,4)*(h//2-1)-h-247 < 2*h and m > 80*h, 'products')
    primes = [n for n in range(2, 542) if all(n%d for d in range(2,isqrt(n)+1))]
    require(len(primes) == 100, 'sieve size')
    a = [F(1)] + [F(0)]*12
    for p in primes:
        for j in range(12,0,-1):
            a[j] -= a[j-1]/p
    bound = (h+38)*sum(a) + sum(comb(100,j) for j in range(13))
    require(bound < F(89,1000)*h, 'sieve')
    print('Sieve upper bound rounded up:', -(-bound.numerator//bound.denominator))
    return dict(minimum_new_primes=str(h//2+1), conditional_maximum_new_primes=str(9*h//10),
                excess_exponent=str(9*h//100), sieve_primes=len(primes), sieve_degree=12)


if __name__ == '__main__':
    counts = check()
    report = dict(title='Recovering coverage after a prime gap', status='ordinary proof and integer certificate',
                  summary=f"Any odd weird multiple of the 12-prime core needs at least {int(counts['minimum_new_primes']):,} new primes. Through {int(counts['conditional_maximum_new_primes']):,} new primes its excess must exceed the core raised to {int(counts['excess_exponent']):,}.",
                  next='Control the second failed width when the first gap has increased the maximum subset-sum gap to h.',
                  counts=counts)
    Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
