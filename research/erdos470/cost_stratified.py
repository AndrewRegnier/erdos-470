"""Exclude bounded numbers of exceptions with a single divisor-sum prime."""

from argparse import ArgumentParser
from bisect import bisect_left
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from functools import lru_cache
from heapq import heapreplace
from math import gcd
from pathlib import Path
from shlex import quote
from shutil import which
from tempfile import TemporaryDirectory

from fifth_power_pairs import background_bound, power_of_two, upgrade
from power_cost_pairs import PERIODS, saturation_ceiling
from prime_power_smooth_excess_two import odd_part, prime
from repunit_pair_thue import check_pair, exact_exponent
from repunit_pair_wheel import certify_small, modulus


def saturated_pairs(slots, baseline):
    first_limit = saturation_ceiling(baseline, slots)
    second_limit = saturation_ceiling(baseline * Fraction(5, 4), slots - 1)
    cutoff = max(1000, 2 * second_limit)
    primes = [p for p in range(3, cutoff, 2) if prime(p)]
    first_primes = primes[:bisect_left(primes, first_limit)]
    factors = {p: upgrade(p) for p in primes}
    first_factors = [(p, factors[p].numerator, factors[p].denominator) for p in first_primes]
    top = [Fraction(cutoff, cutoff - 1)] * (slots - 2)
    tail_bound = top[0] ** len(top) if top else Fraction(1)
    pairs = []
    for r in reversed(primes):
        factor = factors[r]
        if r < second_limit:
            prefix = baseline * factor * tail_bound
            threshold = 2 * prefix.denominator
            pairs.extend(
                (p, r) for p, numerator, denominator in first_factors[:bisect_left(first_primes, r)]
                if prefix.numerator * numerator > threshold * denominator
            )
        if top and factor > top[0]:
            tail_bound *= factor / heapreplace(top, factor)
    return sorted(pairs), (first_limit, second_limit)


def factor_primes(value):
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            yield divisor
            while value % divisor == 0:
                value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        yield value


def multiplicative_order(base, modulus, order):
    for factor in factor_primes(order):
        while order % factor == 0 and pow(base, order // factor, modulus) == 1:
            order //= factor
    return order


def local_log(base, other):
    """Solve the forced base power modulo other**(2+v_other(base-1))."""
    scale = other
    quotient = base - 1
    while quotient % other == 0:
        scale *= other
        quotient //= other
    local_modulus = scale * other
    # The target divided by base is 1 modulo scale. When base is
    # 1 modulo other, LTE forces the exponent minus one to be a
    # multiple of other. Otherwise use the order modulo other.
    stride = other if scale > other else multiplicative_order(base, other, other - 1)
    target = (other - base) * pow(other - 1, -1, local_modulus) % local_modulus
    difference = target * pow(base, -1, local_modulus) % local_modulus - 1
    step = pow(base, stride, local_modulus) - 1
    assert difference % scale == step % scale == 0 and difference != 0
    if step == 0:
        return None, stride
    order = stride * other
    multiple = (difference // scale) * pow(step // scale, -1, other) % other
    return (1 + stride * multiple) % order, order


@lru_cache(None)
def certify_length(base, other, length):
    if length < 3:
        return
    power = ((base**length - 1) // (base - 1)) * (other - 1) + 1
    opposite = exact_exponent(other, power)
    if opposite is not None and opposite >= 3 and prime(opposite):
        raise ArithmeticError(("common repunit", base, other, length, opposite))


def check_forced_prime(base, other, log):
    residue, order = log
    if residue is None:
        return False
    forced = gcd(residue, order)
    if forced == 1:
        return True
    if forced >= 3 and prime(forced) and forced % order == residue:
        certify_length(base, other, forced)
    return False


def allowed(log, period):
    residue, order = log
    step = gcd(period, order)
    return (u for u in range(residue % step, period, step) if gcd(u, period) == 1)


def survives(case, period):
    p, r, first_log, second_log = case
    certify_small(p, r, period)
    m = modulus(period)
    left = {((r - 1)*pow(p, i + period, m) + p - r) % m for i in allowed(first_log, period)}
    return any(((p - 1)*pow(r, j + period, m)) % m in left for j in allowed(second_log, period))


def survives_prime_modulus(case, prime_modulus):
    """Compare one side with a multiplicative coset on the other side."""
    p, r, first_log, second_log = case
    period = prime_modulus - 1
    for length in factor_primes(period):
        certify_length(p, r, length)
        certify_length(r, p, length)
    inverse = pow(p - 1, -1, prime_modulus)
    order = multiplicative_order(r, prime_modulus, period)
    step = gcd(order, second_log[1])
    coset_inverse = pow(r, -second_log[0], prime_modulus)
    order_tests = [order // factor for factor in factor_primes(order)]
    for exponent in allowed(first_log, period):
        power = pow(p, exponent, prime_modulus)
        target = ((r - 1)*power + p - r) * inverse % prime_modulus
        if pow(target * coset_inverse, order // step, prime_modulus) != 1:
            continue
        if all(pow(target, test, prime_modulus) != 1 for test in order_tests):
            return True
    return False


def survives_targeted(case, multiple):
    p, r, first_log, second_log = case
    for base, oriented_case in ((p, (r, p, second_log, first_log)), (r, case)):
        for k in range(2, multiple + 1, 2):
            candidate = k * base + 1
            if candidate <= r or not prime(candidate):
                continue
            if not survives_prime_modulus(oriented_case, candidate):
                return False
    return True


def cubic_replay(pairs, gp, jobs):
    executable = which(gp)
    if executable is None:
        raise FileNotFoundError(gp)
    total = Counter()
    with TemporaryDirectory() as directory:
        wrapper = Path(directory) / "gp"
        wrapper.write_text(f'#!/bin/sh\nexec {quote(executable)} -s 128M "$@"\n')
        wrapper.chmod(0o700)
        with ThreadPoolExecutor(max_workers=jobs) as workers:
            results = workers.map(lambda pair: check_pair(str(wrapper), pair), pairs)
            for pair, counts in zip(pairs, results):
                total.update(counts)
                print(f"Certified pair {pair}: {dict(counts)}", flush=True)
    print(f"Certified cubic replay for {len(pairs)} pairs: {dict(total)}", flush=True)


def verify(slots, baseline, gp, jobs, targeted_multiple, even_lengths):
    pairs, limits = saturated_pairs(slots, baseline)
    bases = {base for pair in pairs for base in pair}
    assert all(base < 10**6 for base in bases)
    if not even_lengths:
        assert all(odd_part(base + 1) <= 10_000 for base in bases)
        for base in bases:
            if power_of_two(base + 1):
                cubic = (base**2 + 1) // 2
                assert cubic <= 10_000 or cubic % 41 == 0
    print(f"Slots {slots}, ceilings {limits}, pairs {len(pairs)}, largest base {max(bases, default=0)}",
          flush=True)
    cases = []
    for p, r in pairs:
        first_log, second_log = local_log(p, r), local_log(r, p)
        if check_forced_prime(p, r, first_log) and check_forced_prime(r, p, second_log):
            cases.append((p, r, first_log, second_log))
    print(f"Pairs after exact opposite-base congruences: {len(cases)}", flush=True)
    if targeted_multiple:
        cases = [case for case in cases if survives_targeted(case, targeted_multiple)]
        print(f"Targeted prime moduli through multiplier {targeted_multiple}: {len(cases)}",
              flush=True)
    for period in PERIODS:
        if not cases:
            break
        cases = [case for case in cases if survives(case, period)]
        print(f"Period {period}: {len(cases)}", flush=True)
    remaining = [case[:2] for case in cases]
    if remaining:
        if gp is None:
            raise ArithmeticError(("uncertified pairs", remaining))
        cubic_replay(remaining, gp, jobs)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--slots", type=int, default=20)
    parser.add_argument("--background-factor", type=Fraction, default=Fraction(1))
    parser.add_argument("--gp", help="PARI/GP executable")
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--targeted-multiple", type=int, default=60)
    parser.add_argument("--even-lengths", action="store_true",
                        help="count representative bases whose exponents are even")
    args = parser.parse_args()
    if args.slots < 2 or args.jobs < 1 or args.targeted_multiple < 0:
        parser.error("at least two slots, one job, and a nonnegative multiplier are required")
    baseline = background_bound() * args.background_factor
    if args.background_factor < 1 or baseline * Fraction(5, 4) >= 2:
        parser.error("background multiplier must leave a positive two-base gap")
    verify(args.slots, baseline, args.gp, args.jobs, args.targeted_multiple, args.even_lengths)


if __name__ == "__main__":
    main()
