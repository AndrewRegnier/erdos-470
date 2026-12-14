"""Replay bridge and the rational estimates of second.md without writing earlier reports."""
from fractions import Fraction as F
import json
from math import gcd, prod
from pathlib import Path

import bridge
from rank import FACTORS, require


def check():
    prior = bridge.check()
    m = prod(p**a for p, a in FACTORS)
    sigma = prod((p**(a+1)-1)//(p-1) for p, a in FACTORS)
    h = gcd(2*m, sigma)
    g = h//2
    require(2*m-sigma != h and m//g > 1 and m % g == 0, 'first prefix')
    require(int(prior['minimum_new_primes']) == g+1, 'wheel baseline')
    M = 5*m  # lower endpoint for inequalities uniform in the first gap prefix
    R = M-h
    w, lo, hi = F(998, 1000), F(33, 100), F(9, 10)
    require(R > 2*h*h and M > 160*h and R > 3*h, 'prefix size')
    require(F(95, 1000)*h > 5 and w**5*M > 1 and 5*w > 4, 'growth')
    # B > M^4. Even after deducting 4M, a proper layer supplies > .998B.
    require(F(999, 1000)-F(4, M**3) > w and w*M**2 > h, 'width and q > M')
    require(F(18, 10)/w < 2 and hi/w < 1, 'initial deficiency and tail')
    require(F(17, 4)*(g-1)-2*(h+247) > F(h, 10)
            and max(h+247, F(17, 4)*(g-1)-h-247) < 2*h, 'wheel offsets')
    require(F(1, 10)-F(8*h, M) > F(1, 20)
            and M**2 > 320, 'paired saving and tail slack')
    require(64/lo + F(2*h, 5)/hi < F(h, 2), 'many small primes')
    require(3*lo < w and hi < w and lo**2*M**4 > hi, 'initial layers')
    require(64*lo > max(4*hi, 2*hi) and w*R > 3*h, 'prime layers')
    require(w*M**2 > 2 and min(4/hi, 60*lo/hi**2)*w > 3, 'paired layers')
    require(F(4, 5)*h**2 < w*R and 2/(w-F(h, M**4)) < F(21, 10),
            'normalized deficiency and single power')
    require(1 + F(21, 10)*h < 3*h and 3*h-1-1 > h, 'top layer')
    require(F(2, 5)*h**2/R < F(1, 5) and g+4 < 9*h//10, 'final bounds')
    return dict(minimum_new_primes=str(g+4),
                conditional_maximum_new_primes=prior['conditional_maximum_new_primes'],
                excess_base=str(4*m), excess_exponent=str(g+2),
                minimum_gap_factor=str(R))


if __name__ == '__main__':
    counts = check()
    report = dict(
        title='Neighboring divisor layers at a second width failure',
        status='ordinary proof and integer certificate',
        summary=f"Any odd weird multiple of the 12-prime core needs at least {int(counts['minimum_new_primes']):,} new primes. Through {int(counts['conditional_maximum_new_primes']):,} new primes its excess exceeds (4m)^{counts['excess_exponent']} and two consecutive new primes must have ratio greater than 5m − h.",
        next='Handle the top layer when the prefix deficiency returns to h and the next prime lies beyond the group.',
        counts=counts)
    Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2)+'\n')
