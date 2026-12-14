"""Certify nonempty local progressions in all excess-17 Pell anchor classes."""

from math import gcd, isqrt, lcm

from excess17_pell_indices import SEEDS, UNIT, fmpz, multiply, power, three_indices


WITNESS_OFFSETS = {
    (SEEDS[0], 25): 5757434,
    (SEEDS[0], 7): 4312320,
    (SEEDS[1], 28): 2717625,
    (SEEDS[1], 10): 15332403,
}
POSSIBLE_BASES = {37, 47, 103, 109, 149, 167, 233, 277,
                  281, 283, 311, 373, 383, 419, 421, 479}
FACTOR_WITNESSES = {(47, 2): 11, (47, 4): 19, (47, 6): 53,
                    (283, 1): 3, (311, 2): 11}


def is_prime(n):
    return n > 1 and all(n % divisor for divisor in range(2, isqrt(n) + 1))


def period_bound(q):
    bound = q - int(fmpz(2).jacobi(q))
    assert power(UNIT, bound, q) == (1, 0)
    return bound


def point(seed, index, modulus):
    return multiply(seed, power(UNIT, index, modulus), modulus)


def exclude_valuation(base, exponent):
    divisor_sum = (base**(2*exponent+1) - 1) // (base-1)
    if gcd(divisor_sum, 7 * 13) > 1:
        return
    witness = FACTOR_WITNESSES.get((base, exponent), divisor_sum)
    assert divisor_sum % witness == 0
    assert any(fmpz(d).jacobi(witness) == -1 for d in (-26, -34))


def check():
    small_primes = [q for q in range(5, 998) if is_prime(q)]
    base = 479
    divisor_sum = base**2 + base + 1
    assert divisor_sum == 43 * 5347 and is_prime(5347)
    base_square_period = base * period_bound(base)
    assert power(UNIT, base_square_period, base**2) == (1, 0)
    finite_period = lcm(base_square_period, period_bound(5347),
                        *(period_bound(q) for q in small_primes))

    for seed in SEEDS:
        period, indices = three_indices(seed, 427)
        assert period == 4 * 3**426 and len(indices) == 2
        total_period = lcm(period, finite_period)
        assert total_period % (3 * period) != 0
        possible_small_bases = set()
        for index in indices:
            c, _ = point(seed, index % 3, 7)
            assert period % 3 == 0 and power(UNIT, 3, 7) == (1, 0)
            assert (9*c*c - 3*c - 55) % 7 == 6
            for q in small_primes:
                if q > base:
                    break
                bound = period_bound(q)
                step = gcd(period, bound)
                if any(point(seed, k, q)[1] == 0 for k in range(index % step, bound, step)):
                    possible_small_bases.add(q)

            offset = WITNESS_OFFSETS[seed, index % 36]
            witness = index + period * offset
            for q in small_primes:
                c, b = point(seed, witness % period_bound(q), q)
                assert (8 + 3*c) % q != 0
                if q <= base:
                    assert (b == 0) == (q == base)
            _, value = point(seed, witness % base_square_period, base**2)
            assert value % base == 0 and value != 0

            for q in (43, 5347):
                c, _ = point(seed, witness % period_bound(q), q)
                assert (9*c*c - 3*c - 55) % q == 0
            print(seed, index % 36, offset)
        assert possible_small_bases == POSSIBLE_BASES

    for base in sorted(POSSIBLE_BASES):
        largest_excluded = {37: 4, 47: 7}.get(base, 2)
        for exponent in range(1, largest_excluded + 1):
            if (base, exponent) != (479, 1):
                exclude_valuation(base, exponent)


if __name__ == '__main__':
    check()
