"""Check the seven-prime 315 anchor with an interval lift for small first primes."""

from fractions import Fraction

from anchors import certify_powers, primes_below, proper_sums, verify_increments
from seven_distinct import SECTORS
from six_distinct import next_prime, stats, tree
from two_prime_primitive import scan


def verify():
    verify_increments()
    m = 315
    proper = proper_sums(m)
    s = m + max(proper)
    D = 2 * m - s
    assert D == 6 and s % 6 == 0

    # The first fresh prime must leave a deficient proper divisor.
    small_primes = [p for p in primes_below(311) if D * p > s and m % p != 0]
    least = small_primes[0]
    for p in small_primes:
        certify_powers(m, p, proper)
        d = D * p - s
        # At the next power the deficiency becomes p*d - s.
        assert d >= 18 and p * d - s >= d

    # The certified interval has C=3, both low sums 0 and 1, and gap 2.
    # Lift to the first of the three remaining primes with deficiency >=18.
    P = next_prime(least)
    K = Fraction(5, m * least)
    L = 1 - Fraction(6, P)
    assert Fraction(12, 18) <= L - K and (P + 1) * L - K >= 1
    # The fixed exponent of 5 keeps the deficiency divisible by 6.
    # The ordinary palette inequalities suffice with two primes remaining.
    L = 1 - Fraction(4, P)
    assert Fraction(4, 6) <= L - K and (P + 1) * L - K >= 1
    assert Fraction(8, 6) <= 1 + L - K and L - K >= 2 * (1 - L + K)

    stats.clear()
    _, slots, factors = SECTORS["315"]
    tree(311, slots, factors, two_prime_scan=scan, skip_anchors=False,
         all_parity_moduli=True)
    print("complete 315", len(small_primes), "first primes by lifting", dict(stats))


if __name__ == "__main__":
    verify()
