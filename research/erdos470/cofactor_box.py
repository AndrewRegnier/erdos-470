"""Primitive-only exclusion certificate for a smooth box and one fresh prime.

F: frozen (prime, exponent) pairs; slots: (prime, minimum exponent,
prime**minimum exponent), with arbitrary larger exponents. A True result
excludes a completion with every proper divisor deficient, when its final
fresh prime power makes the full number weird. False is inconclusive.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod


def _sigma(p, a):
    return (p**(a+1)-1)//(p-1)


def cofactor_box(F, slots, budget=100000):
    if budget < 1:
        return False
    fixed, opened = tuple(F), tuple(slots)
    try:
        factors = fixed + tuple((p, a) for p, a, _ in opened)
        primes = [p for p, _ in factors]
        if (len(primes) != len(set(primes)) or
            any(p < 3 or p % 2 == 0 or a < 0 or
                any(p % d == 0 for d in range(3, isqrt(p)+1, 2))
                for p, a in factors) or
            any(a < 1 or w != p**a for p, a, w in opened)):
            return False
    except (TypeError, ValueError):
        return False
    fixed = tuple((p,a) for p,a in fixed if a)
    for size in range(len(fixed), 0, -1):
        for anchor in combinations(fixed, size):
            f = prod(p**a for p,a in anchor)
            if f > budget:
                continue
            ds = [1]
            for p,a in anchor:
                ds = [d*p**j for d in ds for j in range(a+1)]
            s = sum(ds)
            t = s-f
            common = gcd(f,s)
            if common <= 1:
                continue
            bits = 1
            for d in ds:
                if d < f:
                    bits |= bits << d
            used = {p for p,_ in anchor}
            rest_fixed = [(p,a) for p,a in fixed if p not in used]
            rest_open = [(p,a) for p,a,_ in opened]
            rest = sorted(rest_fixed + rest_open)
            umin = prod(p**a for p,a in rest)
            sfrozen = prod(_sigma(p,a) for p,a in rest_fixed)
            for g in range(3, common+1, 2):
                if common % g or not all((bits >> x)&1 for x in range(0,t+1,g)):
                    continue
                M,H = f//g,t//g
                # Evaluate at minimum powers. Increasing a valuation increases
                # proper-divisor weight and decreases the ratio M/H.
                base, weight = M, H
                for p, a in rest:
                    if p > weight+1 or base > p*weight:
                        break
                    power = p**a
                    total = (base+weight)*_sigma(p,a)
                    base *= power
                    weight = total-base
                else:
                    return True
                sigma_prefix = 1
                valid = True
                for p,a in rest:
                    if p > 1 + H*sigma_prefix:
                        valid = False
                        break
                    sigma_prefix *= _sigma(p,a)
                if not valid:
                    continue
                # The checked even-covered-core theorem applies to every
                # completion once the coefficient coverage has been verified.
                if M <= 2*H and (M+H) % 2 == 0:
                    return True
                c = gcd(2*M*umin,(M+H)*sfrozen)
                if H*c >= M+H:
                    return True
                # For all allowed exponents, sigma(u)/u is at most this
                # rational product. If positive, multiplying by u_min gives
                # a lower bound for the positive integer d.
                index = prod((Fraction(_sigma(p,a),p**a) for p,a in rest_fixed), start=Fraction(1))
                index *= prod((Fraction(p,p-1) for p,_ in rest_open), start=Fraction(1))
                lower = umin*(2*M-(M+H)*index)
                if H*lower >= M+H:
                    return True
    return False
