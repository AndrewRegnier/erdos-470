"""Upper-bound abundancy for prescribed prime factors of the order of 2."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod

SCALE = 10**10
LIMIT = 10**6
CUTOFF = 12000


def ceil_div(a, b):
    return -(-a // b)


def prime_pool():
    """Independently obtain all small primes with order through CUTOFF."""
    spf = list(range(LIMIT + 1))
    for p in range(2, isqrt(LIMIT) + 1):
        if spf[p] == p:
            for i in range(p*p, LIMIT+1, p):
                if spf[i] == i:
                    spf[i] = p
    pool = defaultdict(list)
    for p in range(3, LIMIT+1, 2):
        if spf[p] != p:
            continue
        order = v = p-1
        while v > 1:
            q = spf[v]
            while v % q == 0:
                v //= q
            while order % q == 0 and pow(2, order//q, p) == 1:
                order //= q
        if order <= CUTOFF:
            pool[order].append(p)
    return pool


def unit_log(x):
    """Bound log(x), 1 <= x <= 2, in integer units of 1/SCALE."""
    assert 1 <= x <= 2
    u = (x-1)/(x+1)
    lower = 2*sum(u**j/j for j in range(1, 26, 2))
    upper = lower + 2*u**27/(27*(1-u*u))
    return int(lower*SCALE), ceil_div(upper.numerator*SCALE, upper.denominator)


@cache
def log_bounds(p):
    k = p.bit_length()-1
    lo2, hi2 = unit_log(Fraction(2))
    lo, hi = unit_log(Fraction(p, 2**k))
    return k*lo2+lo, k*hi2+hi


def product_bound(primes):
    weights = prod(Fraction(p,p-1) for p in primes)
    logs = sum(Fraction(log_bounds(p)[1], p-1) for p in primes)
    return weights, (weights*(SCALE+logs)-SCALE)


class Checker:
    def __init__(self, pool):
        self.pool = pool
        self.fixed_mass = defaultdict(int)
        for d, ps in pool.items():
            for p in ps:
                if pow(2, d, p*p) == 1:
                    cost = Fraction(1,p-1)
                else:
                    t = Fraction(1,p)
                    cost = t - t*t/2 + t**3/3
                self.fixed_mass[d] += ceil_div(SCALE*cost.numerator, cost.denominator)
        self.large_log = log_bounds((2*CUTOFF+1).bit_length()-1)[0]

    @cache
    def adjusted_mass(self, d, ell):
        cap = (2*d if ell == -1 else d)
        # A prime in order d is at least cap+1; ratios are bounded by H_h/cap.
        h = d // ((cap+1).bit_length()-1)
        harmonic = 0 if not h else ceil_div(SCALE+log_bounds(h)[1], cap)
        mass = self.fixed_mass[d]
        if ell > 0 and ell in self.pool[d]:
            # Replacing the exponent-one ratio by its limit adds
            # -log(1-1/ell^2) <= 1/(ell^2-1).
            mass += ceil_div(SCALE, ell**2-1)
        if ell == -1:
            # In the odd-order result prime exponents are unrestricted.
            mass = sum(ceil_div(SCALE,p-1) for p in self.pool[d])
        return min(harmonic, mass + ceil_div(SCALE*d, 19*LIMIT))

    @cache
    def corrections(self, known, ell):
        # The default for concrete large orders subtracts log(floor(log2(CUTOFF))).
        c = self.large_log if ell == -1 else log_bounds(CUTOFF.bit_length()-1)[0]
        factor = 2 if ell == -1 else 1
        correction = 0
        def visit(i, d, logs):
            nonlocal correction
            if i == len(known):
                if d > 1:
                    correction += self.adjusted_mass(d, ell) - (SCALE+logs-c)//(factor*d)
                return
            p = known[i]
            while d <= CUTOFF:
                visit(i+1,d,logs)
                d *= p
                logs += log_bounds(p)[1]
        visit(0,1,0)
        w, _ = product_bound(known)
        return correction - (w-1)*c/factor

    def upper(self, known, tail, ell):
        # Known coordinates are exact. Every actual remaining prime is at
        # least the respective placeholder; the order bound is decreasing.
        wk, _ = product_bound(known)
        w, value = product_bound(known+tail)
        factor = 2 if ell == -1 else 1
        value = value/factor + self.corrections(known,ell)
        if tail:
            c = log_bounds((factor*tail[0]+1).bit_length()-1)[0]
            value -= (w-wk)*c/factor
        return value


def check_small_excess(pool, ell, bound=200):
    """Cover the two exceptional even-order classes for small positive excess."""
    assert all(sum(d for d in range(1,n+1) if n % d == 0) < 3*n
               for n in range(1,bound+1,2))
    orders = []
    A, B = 43, 33
    L = ell.bit_length()
    tail = Fraction(0)
    for a in range(A):
        for b in range(B):
            d = 2**a * ell**b
            if d == 1:
                continue
            if d <= CUTOFF:
                orders.extend((p,d) for p in pool[d])
                tail += Fraction(d, 19*LIMIT)
            else:
                tail += Fraction(1+a+b*L, d)
    # Bound 1+a+bL by (1+a)(1+bL) in the unexamined rows.
    tail += Fraction(2*(A+2),2**A)*(Fraction(ell,ell-1)+Fraction(L*ell,(ell-1)**2))
    tail += Fraction(4,ell**B)*(Fraction((1+B*L)*ell,ell-1)+Fraction(L*ell,(ell-1)**2))
    assert tail < 1
    primes = [p for p,d in sorted(orders)]
    assert all(p == ell or pow(2,d,p*p) != 1 for p,d in orders)
    mask = (1 << (bound+1))-1
    for e in range(2,bound+1):
        def visit(start, prefix, sigma_divisor, index, sums, divisors):
            if sums >> e & 1:
                return
            eligible = []
            for j in range(start,len(primes)):
                q = primes[j]
                sig = sigma_divisor if q == ell else sigma_divisor*(q+1)
                if e % gcd(prefix*q, sig) == 0:
                    eligible.append((j,q))
            limit = prod(Fraction(q,q-1) if q == ell else Fraction(q+1,q)
                         for _,q in eligible)*index/(1-tail)
            if limit <= 2:
                return
            assert eligible, (ell,e,prefix)
            j,p = eligible[0]
            visit(j+1,prefix,sigma_divisor,index,sums,divisors)
            weights = list(divisors)
            new_sums = sums
            for a in range(1,9 if p == ell else 2):
                q = p**a
                sp = (p*q-1)//(p-1)
                added = [d*q for d in divisors if d*q <= e]
                weights.extend(added)
                for d in added:
                    new_sums = (new_sums | (new_sums << d)) & mask
                if e % gcd(prefix*q,sigma_divisor*sp) == 0:
                    visit(j+1,prefix*q,sigma_divisor*sp,index*Fraction(sp,q),
                          new_sums,weights)
            if p == ell:
                # For larger exponents keep only the first eight powers,
                # drop the unknown sigma factor, and take its limiting index.
                visit(j+1,prefix*p**8,sigma_divisor,index*Fraction(p,p-1),
                      new_sums,weights)
        visit(0,1,1,Fraction(1),3,[1])


def main():
    check = Checker(prime_pool())
    small = [p for p in range(3,100,2) if all(p%i for i in range(2,isqrt(p)+1))]
    large = [101,103,107,109,113,127,131,137]
    threshold = log_bounds(2)[0]
    branches = 0
    def odd(known, available):
        nonlocal branches
        need = 8-len(known)
        if check.upper(known,tuple((available+large)[:need]),-1) < threshold:
            branches += 1
            return
        assert need
        for i,p in enumerate(available):
            odd(known+(p,),available[i+1:])
        assert check.upper(known,tuple(large[:need]),-1) < threshold
        branches += 1
    odd((),small)
    print('Odd order, up to eight distinct primes:', branches, 'closed bounds')
    for ell in range(7,257,2):
        if all(ell%i for i in range(2,isqrt(ell)+1)):
            assert check.upper((2,ell),(),ell) < threshold
    # Any exceptional prime ell in the dyadic part can increase its
    # exponent-one log index by at most 1/(ell^2-1).
    assert check.upper((2,),(257,),0) + Fraction(SCALE,257**2-1) < threshold
    print('Even order supported on 2 and an odd prime at least 7: deficient')
    for ell in (3,5):
        check_small_excess(check.pool,ell)
    print('Two-prime orders, excess at most 200: excluded')


if __name__ == '__main__':
    main()
