"""Exhaust squarefree primitive candidates with bounded n/gcd(n, sigma(n))."""
import argparse
from array import array
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod


def enumerate_candidates(bound):
    if bound < 3 or isqrt(bound + 1) >= 65536:
        raise ValueError("Choose a bound from 3 through 4294967294")
    # Zero marks primes. Composite entries store only their smallest factor.
    smallest = array("H", [0]) * (bound + 2)
    for p in range(2, isqrt(bound + 1) + 1):
        if smallest[p] == 0:
            for x in range(p*p, bound + 2, p):
                if smallest[x] == 0:
                    smallest[x] = p

    @lru_cache(maxsize=150000)
    def children(p):
        x = p + 1
        while x % 2 == 0:
            x //= 2
        result = []
        while x > 1:
            q = smallest[x] or x
            result.append(q)
            while x % q == 0:
                x //= q
        return tuple(result)

    stats = Counter()
    largest = max_factors = 0

    def certify(primes, roots, n, sigma, k):
        nonlocal largest, max_factors
        excess = sigma - 2*n
        # Removing the largest prime gives the largest proper-divisor index.
        if excess * max(primes) >= 2*n:
            return
        assert excess > 0 and n // gcd(n, sigma) == k
        stats["primitive abundant"] += 1
        largest = max(largest, n)
        max_factors = max(max_factors, len(primes))
        g = n // k
        h = excess // g
        if h == 1:
            assert n % excess == 0 and excess < n
            stats["one divisor"] += 1
            return
        for assignments in product(range(3), repeat=len(roots)):
            u = prod(p for p, slot in zip(roots, assignments) if slot == 1)
            v = prod(p for p, slot in zip(roots, assignments) if slot == 2)
            if u < v and (u + v) % h == 0 and excess % (u + v) == 0:
                t = excess // (u + v)
                assert n % (t*u) == n % (t*v) == 0 and t*(u+v) == excess
                stats["two divisors"] += 1
                return
        divisors = [1]
        for p in primes:
            divisors += [d*p for d in divisors if d*p <= excess]
        divisors.sort()

        def represents(count, value):
            if value == 0:
                return True
            while count:
                i = bisect_right(divisors, value, 0, count) - 1
                if i < 0:
                    break
                if represents(i, value - divisors[i]):
                    return True
                count = i
            return False

        if not represents(len(divisors), excess):
            raise ArithmeticError(f"Odd weird witness {n} with factors {primes}")
        stats["subset-sum checks"] += 1

    def check_roots(k, roots):
        if any(k % q == 0 for p in roots for q in children(p)):
            return
        pool = set(roots)
        todo = list(pool)
        while todo:
            for q in children(todo.pop()):
                if q not in pool:
                    pool.add(q)
                    todo.append(q)
        pool = sorted(pool.difference(roots), reverse=True)
        sigma = prod(p+1 for p in roots)
        if sigma * prod(p+1 for p in pool) <= 2*k*prod(pool):
            return

        def visit(i, n, s, primes, eligible):
            if s > 2*n:
                certify(primes, roots, n, s, k)
                return
            if i == len(pool):
                return
            p = pool[i]
            if p in eligible and all((p+1) % q for q in roots):
                visit(i+1, n*p, s*(p+1), primes+(p,), eligible.union(children(p)))
            visit(i+1, n, s, primes, eligible)

        visit(0, k, sigma, roots, set().union(*(children(p) for p in roots)))

    for k in range(3, bound+1, 2):
        x = k
        roots = []
        while x > 1:
            p = smallest[x] or x
            x //= p
            if x % p == 0:
                break
            roots.append(p)
        if x == 1 and len(roots) >= 2:
            check_roots(k, tuple(roots))
    return stats, largest, max_factors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int, nargs="?", default=30000000)
    options = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    counts, largest, max_factors = enumerate_candidates(options.bound)
    print(dict(counts), "largest candidate", largest, "most factors", max_factors)
