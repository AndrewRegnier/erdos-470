"""Screen pure local prime powers at the smaller divisor-sum prime."""

from collections import defaultdict
from itertools import combinations
from math import gcd, isqrt, lcm

MODULI_827 = (
    3793, 1409, 97, 113, 449, 1201, 2437, 571, 233, 1933, 241, 89,
    617, 409, 19, 2297, 673, 1361, 1747, 4441, 29, 239, 463,
)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def geom_mod(base, length, modulus):
    total = 0
    for _ in range(length):
        total = (base * total + 1) % modulus
    return total


def power_cycle(base, modulus):
    residues = [1]
    value = base % modulus
    while value != 1:
        residues.append(value)
        value = value * base % modulus
    return residues


def exponent_classes(q, length, modulus):
    powers = power_cycle(q, modulus)
    values = {geom_mod(p, length, modulus) for p in range(modulus) if gcd(p, modulus) == 1}
    period = lcm(2, len(powers))
    classes = {j for j in range(1, period, 2) if powers[j % len(powers)] in values}
    return period, classes


def wheel_obstruction(q, length, moduli):
    constraints = []
    for modulus in moduli:
        if modulus % q == 0:
            continue
        period, classes = exponent_classes(q, length, modulus)
        if not classes:
            return (modulus,)
        if len(classes) < period // 2:
            constraints.append((modulus, period, classes))

    for (first, period_a, classes_a), (second, period_b, classes_b) in combinations(constraints, 2):
        common = gcd(period_a, period_b)
        if {j % common for j in classes_a}.isdisjoint(j % common for j in classes_b):
            return first, second
    return None


def geometric_prime_power_exponent(p, length, q):
    value = sum(p**i for i in range(length))
    exponent = 0
    while value % q == 0:
        value //= q
        exponent += 1
    return exponent if value == 1 else None


def screen(limit=1000):
    units24 = [p for p in range(24) if gcd(p, 24) == 1]
    split24 = {1, 5, 7, 11}
    primes = [p for p in range(2, limit + 1) if prime(p)]
    moduli = sorted(set(primes) | {2**8, 3**5, 5**3, 7**3, 11**2, 13**2, 17**2, 19**2})
    allowed = defaultdict(list)
    wheel_proofs = {}
    split_primes = [q for q in primes if q % 24 in split24]
    exact_solutions = set()
    for q in split_primes:
        for length in primes[1:]:
            if length >= q:
                break
            if (q - 1) % length:
                continue
            if not any(geom_mod(p, length, 24) == q % 24 for p in units24):
                continue
            # Check the possible prime bases dividing any wheel modulus.
            for p in primes:
                if p >= 5 and (j := geometric_prime_power_exponent(p, length, q)) is not None:
                    exact_solutions.add((q, length, p, j))
            if any((q, length) == (s, m) for s, m, _, _ in exact_solutions):
                allowed[q].append(length)
                continue
            if length == 3:
                # Nagell--Ljunggren rules out j > 1 at prime p. For j = 1,
                # p^2 < q gives p below the exact search bound above.
                continue
            proof = wheel_obstruction(q, length, moduli)
            if proof is None:
                allowed[q].append(length)
            else:
                wheel_proofs[q, length] = proof
    return split_primes, dict(allowed), wheel_proofs, exact_solutions


def bounded_odd_exponents_827():
    """Sieve the explicit Bugeaud--Mihăilescu exponent bound for length 59."""
    q, length = 827, 59
    bound = 150_000_000
    assert (length - 1)**2 < 2**12 and q**10 > 2**96
    assert 1 + (length - 1) * (1 + 12 * 10 * length**2 * (length - 1)) < bound // 10 * 96
    size = bound // 2
    remaining = (1 << size) - 1  # Bit i represents j = 2*i+1.
    for modulus in MODULI_827:
        assert prime(modulus) and modulus < 10**6 and modulus != q
        period, classes = exponent_classes(q, length, modulus)
        cycle = bytearray(lcm(period // 2, 8) // 8)
        for i in range(8 * len(cycle)):
            if (2 * i + 1) % period in classes:
                cycle[i // 8] |= 1 << (i % 8)
        count = (size + 7) // 8
        repeats, tail = divmod(count, len(cycle))
        remaining &= int.from_bytes(cycle * repeats + cycle[:tail], "little")
    print(f"827, length 59: {bin(remaining).count('1')} odd exponents remain after {len(MODULI_827)} moduli")
    assert not remaining


if __name__ == "__main__":
    split_primes, allowed, wheel_proofs, exact_solutions = screen()
    excluded = sorted(set(split_primes) - set(allowed))
    print(f"Pure local powers excluded at {len(excluded)} of {len(split_primes)} split primes:")
    print(excluded)
    print("Surviving smaller primes and lengths:")
    print(allowed)
    print("Excluding moduli by prime and length:")
    print(wheel_proofs)
    print("Exact solutions with base at most 1000 (q, length, base, exponent):")
    print(sorted(exact_solutions))
    bounded_odd_exponents_827()
    # Theorem 1 excludes all proper powers for prime lengths below 29.
    assert {(q, length) for q, lengths in allowed.items() for length in lengths if length >= 29} == {(827, 59)}
    # If j = 1 then p^2 < q, so every solution is in the exact search.
    assert exact_solutions == {(31, 3, 5, 1)}
    print("Pure sums excluded except G_3(5) = 31. The global reduction leaves q = 5 or 31.")
