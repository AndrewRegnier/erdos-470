"""Finite certificates for the initial block of dynamic212.md, using integers."""
from math import isqrt
assert __debug__


def check(y):
    q = y * y.bit_length()
    sieve = bytearray([1]) * (q + 1)
    for p in range(2, isqrt(q) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes(1 + (q-p*p)//p)
    primes = []
    for p in range(y, q + 1):
        if sieve[p]:
            primes.append(p)
            sieve[2*p-1::p] = bytes((q+1)//p - 1)
    n = len(primes)
    low = [p for p in primes if p < 2*y]
    mask = (1 << (6*y))-1
    bits = 3  # empty or 1
    for p in low:
        bits |= (bits << p) & mask
    h = 29*y//5
    last_hole = (((1 << (h+1))-1) & ~bits).bit_length()-1
    b = last_hole+1
    assert b <= 7*y//2
    width = h-b
    for p in primes[len(low):]:
        assert p <= width+1
        width += p
    total = 1+sum(primes)
    assert 2*(width+b)+1 >= total
    assert total >= 4*y*y+2*b and (len(low)-1)*y >= 2*q
    assert q*q < y**3 and q < y*y and 2*b <= y*y
    for j in range(3, n):
        assert ((n-j)*(n-j-1)*y*y >= 4*q**3 or j*(j-1)*y >= 4*q*q), j
    print(y, q, n, len(low), b, h, total)


if __name__ == '__main__':
    print('Y Q count low B H total')
    for y in (50000, 75000, 100000):
        check(y)
