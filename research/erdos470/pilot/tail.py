"""Exact two-prime extension test for one fixed odd core. No bound on n."""
from collections import Counter
from itertools import combinations, product
import json
from math import isqrt, prod
from pathlib import Path
import tempfile

CORE = {3: 1, 5: 4, 7: 1, 23: 2, 211: 1}
M = prod(p**e for p, e in CORE.items())
START = 150000
LOW = 18


def check(condition, witness):
    if not condition:
        raise ArithmeticError(witness)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def core_interval():
    powers = [[p**i for i in range(e+1)] for p, e in CORE.items()]
    divisors = sorted(prod(t) for t in product(*powers))
    check(divisors[-1] == M and all(prime(p) for p in CORE), CORE)
    bits, total = 1, 0
    for d in divisors[:-1]:
        if d < 12000:
            bits |= bits << d
        else:
            check(d <= total - 2*LOW + 1, (d, total))
        total += d
    seed_width = bits.bit_length() - 2*LOW
    mask = (1 << seed_width) - 1
    check((bits >> LOW) & mask == mask, 'seed interval')
    return sum(divisors), total - LOW


def main():
    sigma, high = core_interval()
    deficiency = 2*M - sigma
    check(deficiency * START > 2*M, 'lower bound')
    # From sigma*p*q > 2M(p-1)(q-1). This bound decreases with p.
    limit = 2*M*(START-1) // (deficiency*START - 2*M)
    check(high - LOW >= limit, 'gap between successive scales')
    # Even at infinite exponents the excess stays below the interval ceiling.
    check((M + LOW)*(2*START - 1) < deficiency*(START - 1)**2, 'uniform upper bound')
    primes = [p for p in range(START, limit+1) if prime(p)]
    counts = Counter()
    minimum_margin = None
    for p, q in combinations(primes, 2):
        if sigma*p*q <= 2*M*(p-1)*(q-1):
            continue
        counts['prime_pairs'] += 1
        for a, b in [(1, 1), (1, 2), (2, 1), (2, 2)]:
            # Cap each exponent at two. For a capped exponent of two
            # allow its limiting abundancy in the deficiency test.
            num, den = sigma, M
            for r, e in ((p, a), (q, b)):
                if e == 1:
                    num *= r+1
                    den *= r
                else:
                    num *= r
                    den *= r-1
            if num <= 2*den:
                counts['deficient_classes'] += 1
                continue
            top = p**a * q**b
            scales = (p+1 if a == 1 else p*p+p+1) * (q+1 if b == 1 else q*q+q+1) - top
            excess = sigma*scales - deficiency*top
            # Combine the intervals scaled by each proper divisor of top.
            check(LOW*scales <= excess <= high*scales, (p,q,a,b,excess,scales))
            margin = excess - LOW*scales
            if minimum_margin is None or margin < minimum_margin:
                minimum_margin = margin
            counts['covered_classes'] += 1
    check(counts['prime_pairs'] > 0, 'empty screen')
    check(counts['deficient_classes'] + counts['covered_classes'] == 4*counts['prime_pairs'], counts)
    print(M, sigma, high, limit, len(primes), counts, minimum_margin)
    report = dict(title="Two unbounded prime powers", status="exact replay",
                  summary=f"For m = {M:,}, the test excludes odd weird m·pᵃ·qᵇ for primes {START:,} ≤ p < q and all positive exponents.",
                  next="Check the argument in Lean and extend the interval test to other cores.", counts=counts)
    path = Path(__file__).with_suffix('.json')
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False) as f:
        json.dump(report, f, indent=2)
    Path(f.name).replace(path)


if __name__ == "__main__":
    main()
