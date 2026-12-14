"""Two-prime completion using only the unreached small excesses when possible."""
from math import gcd

from six_distinct import quick_gap, quick_ranges
from two_prime_powers import scan as scan_small_excesses
from two_prime_primitive import scan as scan_primitive


def scan(m, s, factors, stats, minimum_prime):
    full = tuple(factors)
    c, hi, cap, bits = quick_ranges(full)
    total = s - m
    width = total - 2 * c + 1
    stride = gcd(2 * m, s)
    if c <= cap and 0 < c <= hi and hi == total - c and m <= 4 * total - 2 * c + 1:
        gap = quick_gap(full)
        if 4 * gap * m <= (2 * m - s) * width and 2 * gap * m <= stride * width:
            holes = [e for e in range(stride, c, stride) if not (bits >> e & 1)
                     and (s % 4 != 0 or e % 4 == 2)]
            if holes:
                scan_small_excesses(m, s, holes, stats)
            stats['two-prime interval with isolated holes'] += 1
            return
    scan_primitive(m, s, factors, stats, minimum_prime)
