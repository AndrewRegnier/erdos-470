#!/usr/bin/env python3
"""Exclude all-mixed excess three for a finite range of smaller sum primes."""

import argparse
from fractions import Fraction
from math import isqrt


SCALE = 1 << 48


def primes_below(limit):
    sieve = bytearray(b"\1") * limit
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(limit - 1) + 1):
        if sieve[p]:
            count = (limit - 1 - p * p) // p + 1
            sieve[p * p : limit : p] = b"\0" * count
    return [p for p in range(2, limit) if sieve[p]]


def lengths(q, primes):
    if q % 4 == 1 and q % 24 != 5:
        return []
    modulus = 8 if q % 4 == 1 else 4
    factors = []
    remaining = q - 1
    for ell in primes:
        if ell * ell > remaining:
            break
        if remaining % ell == 0:
            factors.append(ell)
            while remaining % ell == 0:
                remaining //= ell
    if remaining > 1:
        factors.append(remaining)
    orders = [ell for ell in factors if ell % modulus == 1]
    if q % 4 == 3 and all(ell % 24 != 5 for ell in orders):
        return []
    return orders


def tail_bound(orders, q, k):
    order_cost = sum(ell * ell for ell in orders)
    log_floor = q.bit_length() - 1
    return Fraction(2 * order_cost * (k * k + 4 * k + 6),
                    (1 << k) * log_floor * log_floor)


def normalized_unit(p, q, ell):
    """Return G_ell(p) / q^v modulo q for an order-ell root."""
    modulus = q * q
    while pow(p, ell, modulus) == 1:
        modulus *= q
    return ((pow(p, ell, modulus) - 1) // (modulus // q)
            * pow(p - 1, -1, q)) % q


def progression_bound(residue, modulus, low, high, k):
    """Bound scaled reciprocal mass, imposing p = +/-1 mod 12."""
    result = 0
    inverse = pow(modulus, -1, 12)
    stride = 12 * modulus
    for target in (1, 11):
        first = residue + ((target - residue) * inverse % 12) * modulus
        first += ((low - first + stride - 1) // stride) * stride
        if first < high:
            result += (SCALE + first - 1) // first
            if first + stride < high:
                result += (k * SCALE + stride - 1) // stride
    return result


def order_mass(q, ell, small_primes, low, k):
    """Bound reciprocals of bases at one nonramified length."""
    high = 1 << k
    for generator in range(2, q):
        root_generator = pow(generator, (q - 1) // ell, q)
        if root_generator != 1:
            break
    roots = set()
    root = root_generator
    for _ in range(1, ell):
        roots.add(root)
        root = root * root_generator % q
    small = []
    for p in small_primes:
        if p % q in roots and normalized_unit(p, q, ell) == 1:
            small.append(p)
    result = sum((SCALE + p - 1) // p for p in small)

    for root in roots:
        derivative = ell * pow(root, ell - 1, q) * pow(root - 1, -1, q) % q
        inverse = pow(derivative, -1, q)
        residue = root
        modulus = q
        while modulus < high:
            next_modulus = q * modulus
            value = ((pow(residue, ell, next_modulus) - 1)
                     * pow(residue - 1, -1, next_modulus)) % next_modulus
            coefficient = value // modulus
            lift = residue + ((1 - coefficient) * inverse % q) * modulus
            result += progression_bound(lift, next_modulus, low, high, k)
            residue += (-coefficient * inverse % q) * modulus
            modulus = next_modulus
        result += progression_bound(residue, modulus, low, high, k)
    return Fraction(result, SCALE), small


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-q", type=int, default=1000)
    parser.add_argument("--small-cutoff", type=int, default=16384)
    args = parser.parse_args()
    assert args.small_cutoff >= 16
    primes = primes_below(max(args.max_q + 1, args.small_cutoff))
    small_primes = [p for p in primes if p < args.small_cutoff and p % 12 in (1, 11)]
    q_count = 0
    tested = 0
    largest = (Fraction(0), 0)
    open_rows = []

    for q in primes:
        if q > args.max_q:
            break
        if q % 24 not in (1, 5, 7, 11):
            continue
        q_count += 1
        orders = lengths(q, primes)
        if not orders:
            continue
        tested += 1
        k = args.small_cutoff.bit_length()
        while tail_bound(orders, q, k) >= Fraction(1, 16):
            k += 1
        base_floor = (24 if q % 4 == 3 else 2) * q + 1
        bound = (Fraction(1, base_floor) + Fraction(1, q * (q + 1))
                 + tail_bound(orders, q, k))
        hits = []
        for ell in orders:
            mass, small = order_mass(q, ell, small_primes, args.small_cutoff, k)
            bound += mass
            hits.extend((p, ell) for p in small)
        largest = max(largest, (bound, q))
        if bound >= Fraction(1, 2):
            open_rows.append((q, float(bound), hits))

    print(f"q <= {args.max_q}: {q_count} split primes, {tested} need mass estimates")
    print(f"Largest reciprocal bound: {float(largest[0]):.10f} at q={largest[1]}")
    print(f"Unresolved q: {len(open_rows)}")
    for q, bound, hits in open_rows:
        print(f"  q={q}: {bound:.10f}, small bases and lengths={hits}")
    return bool(open_rows)


if __name__ == "__main__":
    raise SystemExit(main())
