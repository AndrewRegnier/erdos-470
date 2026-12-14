"""Search excess two with 3||n, no five, and four exceptional powers."""

from collections import Counter
from fractions import Fraction
from math import gcd, prod

from mersenne_three_once import SMALL, prime, tail_upper
from prime_power_smooth_excess_two import subsets

OMITTED_MERSENNES = tail_upper(0)


def mersenne_base(p):
    return (p & (p + 1)) == 0


def floor_upper(x):
    """Largest integer strictly less than x."""
    return (x.numerator - 1) // x.denominator


def first_coprime_power(row, radical):
    p, power, sigma, opened = row
    while opened and gcd(sigma, radical) != 1:
        power *= p
        sigma = p * sigma + 1
    return p, power, sigma, opened


class Search:
    def __init__(self):
        self.counts = Counter()
        self.max_prime = Counter()

    def witness(self, n, rows):
        raise ArithmeticError(('excess-two witness', n, rows))

    def split(self, rows, remaining, previous):
        free = [(p * power, j) for j, (p, power, _, opened) in enumerate(rows) if opened]
        if not free:
            raise ArithmeticError(('unresolved Mersenne tail', rows, remaining, previous))
        _, j = min(free)
        p, power, sigma, _ = rows[j]
        self.counts['split exponent'] += 1
        self.visit(rows[:j] + ((p, power, sigma, False),) + rows[j+1:], remaining, previous)
        radical = prod(row[0] for row in rows)
        raised = first_coprime_power((p, p * power, p * sigma + 1, True), radical)
        self.visit(rows[:j] + (raised,) + rows[j+1:], remaining, previous)

    def visit(self, rows, remaining, previous):
        self.counts['nodes'] += 1
        n = prod(row[1] for row in rows)
        sigma = prod(row[2] for row in rows)
        # Every proper divisor of an excess-two solution in this sector is deficient.
        if sigma >= 2 * n:
            if remaining == 0 and sigma == 2 * (n + 1):
                self.witness(n, rows)
            self.counts['nondeficient minimum'] += 1
            return

        upper = OMITTED_MERSENNES
        for p, power, g, opened in rows:
            upper *= Fraction(p, p - 1) if opened else Fraction(g, power)
        low = previous + 2
        if upper * Fraction(low, low - 1)**remaining <= 2:
            self.counts['deficient upper'] += 1
            return
        opened = any(row[3] for row in rows)
        if remaining == 0 or upper >= 2:
            self.split(rows, remaining, previous)
            return

        high = floor_upper(2 * remaining / (2 - upper))
        deficiency = 2 * n - sigma
        if remaining == 1 and not opened:
            # Handle the only completion that could equal n*q separately.
            q, remainder = divmod(sigma - 2, deficiency)
            if (not remainder and low <= q <= high and not mersenne_base(q)
                    and n % q and sigma % q and gcd(n, q+1) == 1 and prime(q)):
                self.witness(n * q, rows + ((q, q, q+1, False),))
        if remaining >= 2 or not opened:
            low = max(low, sigma // deficiency + 1)
        if remaining == 1:
            deletion = max(Fraction(sigma // g * (g - power), n // p)
                           for p, power, g, _ in rows)
            low = max(low, int(deletion / (2 - deletion)) + 1)
        if low > high:
            self.counts['empty prime interval'] += 1
            return
        self.max_prime[remaining] = max(self.max_prime[remaining], high)
        fixed_sigma = prod(g for _, _, g, free in rows if not free)
        radical = prod(row[0] for row in rows)
        for q in range(low | 1, high + 1, 2):
            if upper * Fraction(q, q - 1)**remaining <= 2:
                break
            if radical % q == 0 or fixed_sigma % q == 0 or not prime(q):
                continue
            extended = radical * q
            compatible = tuple(first_coprime_power(row, extended) for row in rows)
            minimum = 2 if mersenne_base(q) else 1
            power = q**minimum
            row = first_coprime_power((q, power, (q * power - 1) // (q - 1), True), extended)
            self.counts['exceptional base choices'] += 1
            self.visit(compatible + (row,), remaining - 1, q)

    def run(self):
        for group in subsets(SMALL):
            self.visit(((3, 3, 4, False),) + tuple((p, p, p+1, False) for p in group), 4, 5)
        print(dict(self.counts), 'largest prime endpoints', dict(self.max_prime), 'unresolved: 0')


if __name__ == '__main__':
    Search().run()
