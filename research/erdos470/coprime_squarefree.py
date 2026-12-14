"""Minimum support for an odd squarefree nondeficient n coprime to sigma(n)."""
from argparse import ArgumentParser
from functools import lru_cache
from math import gcd, isqrt, prod

@lru_cache(None)
def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def first_support(budget):
    boxes = 0
    def visit(support, n, sigma, first, left):
        nonlocal boxes
        boxes += 1
        if sigma >= 2*n:
            return support
        if not left:
            return None
        # The remaining ratios are each at most (q+1)/q. This bound
        # decreases with q, so the first failure closes the infinite tail.
        q = first
        while sigma*(q+1)**left >= 2*n*q**left:
            if prime(q) and gcd(n, q+1) == 1:
                # Relax conflicts among the remaining primes. Their greatest
                # possible product is bounded by the first left allowed ratios.
                r = q
                top, bottom = sigma, n
                for _ in range(left):
                    while not prime(r) or gcd(n,r+1) != 1:
                        r += 2
                    top *= r+1
                    bottom *= r
                    r += 2
                if top < 2*bottom:
                    break
                ans = visit(support+(q,), n*q, sigma*(q+1), q+2, left-1)
                if ans is not None:
                    return ans
            q += 2
        return None
    result = visit((),1,1,3,budget)
    return boxes, result

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("max_primes", type=int, nargs="?", default=22)
    args = parser.parse_args()
    for k in range(1,args.max_primes+1):
        boxes, support = first_support(k)
        print(k, boxes, support, flush=True)
        if support is not None:
            n = prod(support)
            sigma = prod(p+1 for p in support)
            assert gcd(n,sigma)==1 and sigma>=2*n
            break
