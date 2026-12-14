"""Exclude equal repunits with odd prime lengths for the 96 retained base pairs."""

import argparse
from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from math import gcd, isqrt
from subprocess import run


@lru_cache(None)
def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def retained_pairs():
    return [(3, r) for r in (5, 7, 11, 13, 17, 19, 23)] + [
        (5, r) for r in range(7, 440) if prime(r)
    ] + [(7, 11), (7, 13), (11, 13), (11, 17), (11, 19), (13, 17), (13, 19)]


@lru_cache(None)
def power_cycle(base, modulus):
    """Powers of a unit, indexed by the exponent modulo its order."""
    values = [1]
    value = base % modulus
    while value != 1:
        values.append(value)
        value = value * base % modulus
    return tuple(values)


def candidate_powers(base, modulus, opponent_order, residue):
    if modulus % base == 0:
        # The moduli are prime powers of degree at most five, and lengths are at least five.
        return (0,)
    values = power_cycle(base, modulus)
    period = len(values)
    order_overlap = gcd(period, opponent_order)
    parity_overlap = gcd(period, 6)
    possibilities = {
        value for e, value in enumerate(values)
        if (e - 1) % order_overlap == 0 and (e - residue) % parity_overlap == 0
        and gcd(e, period) == 1
    }
    # A prime exponent sharing a factor with the period must itself divide the period.
    possibilities.update(
        values[e % period] for e in range(5, period + 1)
        if period % e == 0 and prime(e) and e % 6 == residue and (e - 1) % opponent_order == 0
    )
    return possibilities


MODULI = sorted(
    {m for m in range(2, 400) if prime(m)}
    | {p**h for p in (2, 3, 5, 7, 11, 13, 17) for h in range(2, 6) if p**h <= 1000}
)


def modular_obstruction(p, r, i, j):
    p_order = len(power_cycle(p, r))
    r_order = len(power_cycle(r, p))
    # The original equation modulo the other base forces both exponents to be 1
    # modulo the corresponding multiplicative order.
    if (i - 1) % gcd(p_order, 6) or (j - 1) % gcd(r_order, 6):
        return 1
    for modulus in MODULI:
        right = {
            (p - 1)*value % modulus
            for value in candidate_powers(r, modulus, r_order, j)
        }
        if not any(
            ((r - 1)*value - (r - p)) % modulus in right
            for value in candidate_powers(p, modulus, p_order, i)
        ):
            return modulus
    return None


def exact_exponent(base, value):
    exponent = 0
    while value > 1 and value % base == 0:
        exponent += 1
        value //= base
    return exponent if value == 1 else None


def thue_solutions(gp, p, r, i, j):
    # i and j specify the lengths modulo six, with residues 1 or 5.
    a = (r - 1)*p**(i % 3)
    b = (p - 1)*r**(j % 3)
    c = r - p
    divisor = gcd(a, b)
    if c % divisor:
        return []
    a, b, c = a//divisor, b//divisor, c//divisor
    command = (
        f'iferr(solutions = thue(thueinit({a}*x^3 - {b}, 1), {c}), '
        'exception, print(exception); quit(1));\n'
        'print(solutions); quit(0);\n'
    )
    process = run([gp, "-fq"], input=command, capture_output=True, text=True, timeout=180)
    if process.returncode or process.stderr.strip():
        raise ArithmeticError((p, r, i, j, process.stdout, process.stderr))
    solutions = literal_eval(process.stdout)
    if not isinstance(solutions, list) or any(
        not isinstance(pair, list) or len(pair) != 2
        or any(type(coordinate) is not int for coordinate in pair)
        or a*pair[0]**3 - b*pair[1]**3 != c
        for pair in solutions
    ):
        raise ArithmeticError((p, r, i, j, "invalid GP output", solutions))
    return solutions


def check_pair(gp, pair):
    p, r = pair
    if not (2 < p < r and prime(p) and prime(r)):
        raise ValueError(f"expected two increasing odd primes, got {pair}")
    # G_u(p) = G_v(r) > 1 implies u > v. Handle the case v = 3 directly.
    u = exact_exponent(p, (p - 1)*(1 + r + r*r) + 1)
    if u is not None and u > 3 and prime(u):
        raise ArithmeticError(("common repunit", p, r, u, 3))

    stats = Counter(direct=1)
    for i in (1, 5):
        for j in (1, 5):
            if modular_obstruction(p, r, i, j) is not None:
                stats["modular"] += 1
                continue
            solutions = thue_solutions(gp, p, r, i, j)
            stats["thue"] += 1
            stats["thue solutions"] += len(solutions)
            for x, y in solutions:
                x_power = exact_exponent(p, x)
                y_power = exact_exponent(r, y)
                if x_power is None or y_power is None:
                    continue
                u, v = 3*x_power + i % 3, 3*y_power + j % 3
                if u > v >= 5 and u % 6 == i and v % 6 == j and prime(u) and prime(v):
                    raise ArithmeticError(("common repunit", p, r, u, v))
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp", help="path to PARI/GP")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--pair", metavar=("P", "R"), type=int, nargs=2, action="append")
    args = parser.parse_args()
    pairs = args.pair or retained_pairs()
    total = Counter()
    with ThreadPoolExecutor(max_workers=args.jobs) as workers:
        checks = workers.map(lambda pair: check_pair(args.gp, pair), pairs)
        for (p, r), stats in zip(pairs, checks):
            total.update(stats)
            print(p, r, dict(stats), flush=True)
    print(f"Closed {len(pairs)} prime pairs", dict(total), flush=True)


if __name__ == "__main__":
    main()
