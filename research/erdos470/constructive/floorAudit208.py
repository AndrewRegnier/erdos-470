from math import isqrt
from fractions import Fraction

bound = 100_000
sigma = [0] * (bound + 1)
for d in range(1, bound + 1, 2):
    for n in range(d, bound + 1, 2 * d):
        sigma[n] += d

def divisors(n):
    low = [d for d in range(1, isqrt(n) + 1, 2) if n % d == 0]
    return low + [n // d for d in reversed(low) if n != d * d]

def prime(n):
    return n >= 3 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))

def factors(n):
    for p in range(3, isqrt(n) + 1, 2):
        if n % p == 0:
            power = 1
            while n % p == 0:
                n //= p
                power *= p
            yield p, power
    if n > 1:
        yield n, n

odd_floors = prime_floors = deficient_powers = all_floors = violations = 0
best = Fraction(0)
for c in range(3, bound + 1, 2):
    d = 2 * c - sigma[c]
    if d <= 0:
        continue
    q = (2 * c - 1) // d
    if q < 3 or q % 2 == 0 or not (q * d < 2 * c < (q + 1) * d):
        continue
    decomposition = list(factors(c))
    if q <= decomposition[-1][0]:
        continue
    odd_floors += 1
    if not prime(q):
        continue
    prime_floors += 1
    power = q
    while power < 2 * c:
        n = c * power
        ds = divisors(n)
        deficiency = 2 * n - sum(ds)
        if deficiency <= 0:
            break
        deficient_powers += 1
        for p, full_power in decomposition:
            core = n // full_power
            dc = 2 * core - sum(divisors(core))
            if not p * dc < 2 * core < (p + 1) * dc:
                break
        else:
            all_floors += 1
            subtotal = sum(ds[:-1])
            gap = 0
            for digit in reversed(ds[:-1]):
                subtotal -= digit
                gap = max(gap, digit - subtotal)
            best = max(best, Fraction(gap, deficiency))
            violations += 2 * gap > deficiency
        power *= q
observed = (odd_floors, prime_floors, deficient_powers, all_floors, violations)
assert observed == (99, 48, 49, 45, 0), observed
assert best == Fraction(1, 3), best
print(f"direct_odd_core_audit cap={bound} odd_floors={odd_floors} prime_floors={prime_floors} "
      f"deficient_powers={deficient_powers} all_floors={all_floors} violations={violations} best_ratio={best}")
