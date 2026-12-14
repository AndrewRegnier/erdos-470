"""Independent integer certificate for the large-rank obstruction in rank.md."""
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
import tempfile

FACTORS = [(3,4), (7,5), (19,3), (29,1), (43,1), (47,1), (181,1),
           (10903,1), (22343,1), (89371,1), (458401,1), (11526577,1)]
L = 19


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def verify():
    powers = []
    previous = 1
    for p, e in FACTORS:
        require(p > previous and p % 2 and e >= 1, (p,e))
        require(all(p % i for i in range(2, isqrt(p)+1)), p)
        powers.append([p**i for i in range(e+1)])
        previous = p
    digits = sorted(prod(t) for t in product(*powers))
    m = digits.pop()
    r = sum(digits)
    s = prod(sum(row) for row in powers)
    require(s == m+r and r < m and 2*r >= m+L, 'core index')
    h = gcd(2*m, s)
    require(h >= L, 'common divisor')
    total, gap = 0, 0
    attainable = {0}
    for d in digits:
        gap = max(gap, d-total)
        if total < 116:
            attainable |= {v+d for v in attainable}
            if total+d >= 116:
                require(total+d == 116, "seed total")
                require(all(i in attainable for i in range(L, total+d-L+1)), 'seed')
        else:
            require(d <= total-2*L+1, ('insertion',d))
        total += d
    require(total >= 116 and total == r, 'sum')
    for (p, e), row in zip(FACTORS, powers):
        excess = s//sum(row)*(sum(row)+p**(e+1))-2*m*p
        require(L <= excess <= r-L, ('exponent lock', p, excess))
    bound = h*(r-2*L+1)//(2*m*gap)
    print('m, sigma, R, h, G, K:', m,s,r,h,gap,bound)
    require(bound == 737732878201402387738, 'published threshold')
    return dict(core_primes=len(FACTORS), proper_divisors=len(digits),
                insertion_gap=gap, minimum_new_primes=str(bound+1))


if __name__ == '__main__':
    counts = verify()
    report = dict(title="A 12-prime divisor forces a large support", status="integer certificate",
                  summary="Any odd weird multiple of the specific 12-prime core in the proof needs at least 737,732,878,201,402,387,739 additional distinct primes.",
                  next="Extend the argument to broader classes of divisors and formalize the rank bound.", counts=counts)
    dest = Path(__file__).with_suffix('.json')
    with tempfile.NamedTemporaryFile('w', dir=dest.parent, delete=False) as tmp:
        json.dump(report, tmp, indent=2)
    Path(tmp.name).replace(dest)
