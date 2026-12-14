"""Dual bounds for the square cofactor of a dominant excess-two power.
Run with python-flint and assertions enabled. All bounds use integers.
"""
from functools import cache
from math import isqrt
from flint import fmpz, fmpz_mod_poly_ctx

P = 10**9 + 1
B = 4096


def dual(a):
    @cache
    def possible(r):
        assert fmpz(r).is_prime()
        X = fmpz_mod_poly_ctx(r).gen()
        T = X**a - 2*X + 2
        for root, _ in T.roots():
            x = int(root)
            z = 2*(sum(x**i for i in range(a+1)) - 2*x)
            if pow(z, (r-1)//2, r) != r-1:
                return True
        # Independently check every negative verdict without root extraction.
        # On every linear factor of T, the Euler test must evaluate to -1.
        linear = T.gcd(pow(X, r, T)-X)
        if linear.degree() > 0:
            Z = 2*(sum(X**i for i in range(a+1)) - 2*X)
            assert (pow(Z, (r-1)//2, linear)+1) % linear == 0
        return False

    def weight(q):
        for e in range(2, 50, 2):
            if (q-1)**B*q**e >= q**B or q**e > 10**35:
                return q**e
            s = (q**(e+1)-1)//(q-1)
            if all(possible(int(r)) for r, _ in fmpz(s).factor() if s % int(r) == 0):
                return q**e
        return q**50

    top, bot = (2*(P-1))**B, P**B
    included = 0
    q = 3
    while (q-1)**B*q*q < q**B:
        if all(q % d for d in range(2, isqrt(q)+1)):
            def F(x):
                return sum(x**i for i in range(a+1)) - 2*x
            if any(F(x) % q == 0 for x in range(q)):
                w = weight(q)
                if (q-1)**B*w < q**B:
                    top *= (q-1)**B*w
                    bot *= q**B
                    included += 1
        q += 2
    power = len(str(top//bot))-1
    assert top >= bot*10**power and power >= 120
    return power, included


if __name__ == '__main__':
    for a in (5, 7, 9, 11, 13):
        print(a, *dual(a))
