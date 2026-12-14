"""Branch on exceptional prime powers for excess two over a multiple of fifteen."""
import argparse
from collections import Counter
from math import gcd, prod

from mersenne_three_once import SMALL, TAIL, coordinate, prime, tail_upper, tighten
from prime_power_smooth_excess_two import subsets


def entries(p, first):
    for a in range(first, max(first, 7) + 1):
        fixed = a < max(first, 7)
        row = coordinate(p, a, fixed)
        if not fixed or gcd(row[2], 15) == 1:
            yield row


class Search:
    def __init__(self):
        self.stats = Counter()
        self.max_last = 0

    def refine(self, rows, i, slots, last):
        self.stats['splits'] += 1
        choices = [(p*power, j) for j, (p, power, _, open_) in enumerate(rows) if open_]
        pivot = min(choices, default=None)
        if pivot is not None and (i == len(TAIL) or pivot[0] <= tail_upper(i).numerator):
            _, j = pivot
            for fixed in (True, False):
                self.visit(rows[:j] + (tighten(rows[j], fixed),) + rows[j+1:], i, slots, last)
            return
        if i == len(TAIL):
            raise ArithmeticError(('unresolved', rows, i, slots))
        p = 2**TAIL[i] - 1
        self.visit(rows, i+1, slots, last)
        if all(row[0] != p for row in rows):
            self.visit(rows + (coordinate(p, 1),), i+1, slots, last)

    def visit(self, rows, i, slots, last):
        # An exact completion has its divisor sum coprime to every present prime.
        radical = prod(r[0] for r in rows)
        if any(r[3] and gcd(r[2], radical) > 1 for r in rows):
            adjusted = []
            for row in rows:
                while row[3] and gcd(row[2], radical) > 1:
                    row = tighten(row, False)
                adjusted.append(row)
            rows = tuple(adjusted)
        m = prod(r[1] for r in rows)
        s = prod(r[2] for r in rows)
        fixed_sigma = prod(r[2] for r in rows if not r[3])
        if gcd(m, fixed_sigma) > 1:
            self.stats['gcd'] += 1
            return
        if s >= 2*m:
            if not slots and s == 2*m+2:
                raise ArithmeticError(('exact solution', rows))
            self.stats['nondeficient minimum'] += 1
            return
        upper_n = prod(r[0] if r[3] else r[2] for r in rows)
        upper_d = prod(r[0]-1 if r[3] else r[1] for r in rows)
        upper_n *= tail_upper(i).numerator
        upper_d *= tail_upper(i).denominator
        p = last + 2
        if upper_n*p**slots <= 2*upper_d*(p-1)**slots:
            self.stats['upper deficient'] += 1
            return
        if not slots or upper_n >= 2*upper_d:
            self.refine(rows, i, slots, last)
            return
        # Bernoulli: (1-1/p)^slots >= 1-slots/p.
        high = (2*upper_d*slots-1)//(2*upper_d-upper_n)
        deficiency = 2*m-s
        p = max(p, (s-2 + deficiency-1)//deficiency)
        if slots == 1:
            self.max_last = max(self.max_last, high)
        intrinsic_high = (2*m*slots-1)//(2*m-s)
        if (high - max(p, intrinsic_high) > (4 if slots == 1 else 10000)
                and (i < len(TAIL) or any(r[3] for r in rows))):
            self.refine(rows, i, slots, last)
            return
        occupied = {r[0] for r in rows}
        for q in range(p | 1, high+1, 2):
            if q in occupied or fixed_sigma % q == 0:
                continue
            if (q > 10000 and pow(2, q-1, q) != 1) or not prime(q):
                continue
            first = 2 if (q & (q+1)) == 0 else 1
            for row in entries(q, first):
                self.visit(rows+(row,), i, slots-1, q)


def run(nine, smaller=None):
    search = Search()
    pool = [p for p in SMALL if not nine or p != 7]
    for r3 in (entries(3, 2) if nine else [coordinate(3, 1)]):
        for r5 in entries(5, 2):
            for chosen in subsets(pool):
                rows = (r3, r5) + tuple(coordinate(p, 1) for p in chosen)
                if smaller is None:
                    search.visit(rows, 0, 2 if nine else 3, 7 if nine else 5)
                elif smaller not in chosen:
                    for row in entries(smaller, 2 if smaller & (smaller+1) == 0 else 1):
                        search.visit(rows+(row,), 0, 1 if nine else 2, smaller)
            print('closed powers', r3[:2], r5[:2], 'nodes', sum(search.stats.values()), flush=True)
        print('checked 3-power minimum', r3[1], 'open', r3[3], dict(search.stats), flush=True)
    print('largest final endpoint', search.max_last, 'unresolved 0')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--nine', action='store_true')
    parser.add_argument('--smaller', type=int)
    args = parser.parse_args()
    run(args.nine, args.smaller)
