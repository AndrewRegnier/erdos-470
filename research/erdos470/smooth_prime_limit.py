"""Exclude odd weird n with 3-smooth sigma and largest prime at most 2^512-1."""
from fractions import Fraction
from math import gcd, isqrt, prod

from three_smooth_excess import FORBIDDEN, PRIMES, UPPER, check, forced, restrict


def large_deficiency(h):
    """Exclude N > 10000 with 2N - sigma(N) = 6h for h = 1, 5, 7."""
    def visit(i, offset, rows, upper, absent, n, sigma):
        if upper <= Fraction(3, 2) * (1 - Fraction(3*h, 10000)):
            return
        if sigma >= 2*n:
            return
        if any(forced(offset, rows, p, -h) for p in FORBIDDEN + absent):
            return
        if any(forced(offset, rows, p*p, -h) for p in (5, 7, 11, 17, 23, 31)):
            return
        assert i < len(PRIMES) and PRIMES[i] <= 12000
        p = PRIMES[i]
        restricted, required = restrict(offset, rows, p, -h)
        if restricted:
            visit(i+1, *restricted, upper, absent, n*p, sigma*(p+1))
        if not required:
            visit(i+1, offset, rows, upper*p/(p+1), absent + [p], n, sigma)

    visit(0, [0, 0], [[1, 0], [0, 1]], UPPER, [], 3, 4)


def divisors(primes):
    ds = [1]
    for p in primes:
        ds += [p*d for d in ds]
    return sorted(ds)


def subset_bits(ds):
    bits = 1
    for d in ds:
        bits |= bits << d
    return bits


def successors(bits):
    """Return a superset. Every discarded odd base fails a primality condition."""
    limit = 1 << bits
    trial_primes = [p for p in range(3, 1000, 2)
                    if all(p % i for i in range(3, isqrt(p)+1, 2))]
    sieve = prod(trial_primes)
    values = []
    power = 1
    while 2*power <= limit:
        v = 2*power
        while v <= limit:
            p = v-1
            if p in trial_primes or (p > 1000 and gcd(sieve, p) == 1
                                     and pow(2, p-1, p) == 1):
                values.append(v)
            v *= 2
        power *= 3
    return sorted(values)


def verify(bits=512):
    assert bits == 512
    for h in (1, 5, 7):
        large_deficiency(h)
    for n in range(1157, 10001, 2):
        if n % 3:
            continue
        sigma = sum(d for d in range(1, n+1) if n % d == 0)
        if 0 < 2*n - sigma < 66:
            for p in (2, 3):
                while sigma % p == 0:
                    sigma //= p
            assert sigma != 1
    # The interval certificates below have lower endpoint at most 68.
    for h in range(1, 12, 2):
        if h % 3:
            check(h)
    values = successors(bits)
    scale = 1 << (bits + 64)
    suffix = [0]*(len(values)+1)
    for i in reversed(range(len(values))):
        suffix[i] = suffix[i+1] + (scale+values[i]-1)//values[i]
    finite_jump = max(v*t for v, t in zip(values, suffix))
    assert finite_jump <= 9*scale
    # Each 3-adic exponent below the cutoff contributes at most 2/limit
    # to the omitted reciprocal tail. All larger exponents together add 3/limit.
    omitted = (2*bits+3)*(scale >> bits)
    suffix = [t+omitted for t in suffix]
    assert max(v*t for v, t in zip(values, suffix) if v <= 1 << 500) <= 9*scale
    jump = 9*scale
    count = [0, 0, 0]

    def visit(primes, start):
        ds = divisors(primes)
        n, sigma = ds[-1], sum(ds)
        d, total = 2*n-sigma, sigma-n
        count[0] += 1
        if d <= 0:
            assert subset_bits(ds[:-1]) >> (-d) & 1
            count[1] += 1
            return
        if 2*n*suffix[start] <= d*scale:
            return
        if n > 1155:
            attainable = subset_bits(ds[:-1])
            for c in range(1, min(68, total//2)+1):
                width = total-2*c+1
                if (attainable >> c) & ((1 << width)-1) != (1 << width)-1:
                    continue
                fringe = [i for i in range(c+1) if attainable >> i & 1]
                gap = max([1]+[b-a for a,b in zip(fringe,fringe[1:])])
                if 2*gap*n*jump <= 66*width*scale and n <= 4*total-2*c+1:
                    count[2] += 1
                    return
                break
        assert 2*n*omitted <= d*scale
        for i in range(start, len(values)):
            if 2*n*suffix[i] <= d*scale:
                break
            p = values[i]-1
            # This tree reaches only small successor bases. Certify them exactly.
            assert p < 10000
            if all(p % j for j in range(2, isqrt(p)+1)):
                visit(primes+(p,), i+1)

    assert values[0] == 4
    visit((3,), 1)
    print(bits, 'bits;', len(values), 'successors;', count, 'nodes/terminal/lifts')


def large_successor_bound(base, fixed_exponents):
    """Bound v times the reciprocal tail for one family of large successors."""
    other = 5-base
    period = 720
    terms = 12
    scale = 1 << 36
    primes = [p for p in range(5, 5000, 2)
              if all(p % j for j in range(2, isqrt(p)+1))
              and pow(base, period, p) == 1]
    wheel = prod(primes)
    rows = {b: [gcd(pow(base, a, wheel)*other**b-1, wheel) == 1
                for a in range(period)] for b in fixed_exponents}
    largest = 0
    for k in fixed_exponents:
        # Each omitted geometric tail is at most 2/2^terms.
        bounds = [len(rows)*2*(scale >> terms)]*period
        for b in fixed_exponents:
            ratio = Fraction(other**k, other**b)
            shift = 0
            while ratio > 1:
                ratio /= base
                shift += 1
            while ratio <= Fraction(1, base):
                ratio *= base
                shift -= 1
            for j in range(terms):
                contribution = -((-ratio.numerator*scale)//(ratio.denominator*base**j))
                for a in range(period):
                    if rows[b][(a+shift+j) % period]:
                        bounds[a] += contribution
        largest = max(largest, max((w for a, w in enumerate(bounds) if rows[k][a]), default=0))
    return Fraction(largest, scale)


if __name__ == '__main__':
    verify(512)
    assert large_successor_bound(2, range(10)) < 9
    assert large_successor_bound(3, range(1, 13)) < 9
    assert large_successor_bound(2, range(5)) + large_successor_bound(3, range(1, 6)) < 9
