"""Exclude four intrinsic near primes, allowing every exponent and core size."""
from itertools import product
from math import prod
from flint import fmpz_poly as Poly
from affine_gap_search import OFFSETS
from affine_gap_all_powers import geo


def verify(cutoff=256):
    # x = cutoff + u, with u >= 0; polynomial signs follow coefficientwise.
    x = Poly([cutoff,1])
    ps = [x+c for c in OFFSETS]
    exponents = tuple(product((1,2),repeat=4))
    counts = [0,0]
    for z in range(-38,6):
        m4 = 3*x-z  # four times the core
        for ex in exponents:
            low_den = prod(p**a for p,a in zip(ps,ex))
            low_num = prod(sum(p**j for j in range(a+1)) for p,a in zip(ps,ex))
            hi_num = prod((p+1 if a==1 else p) for p,a in zip(ps,ex))
            hi_den = prod((p if a==1 else p-1) for p,a in zip(ps,ex))
            insufficient = m4*hi_den-(m4-12)*hi_num
            if all(c>=0 for c in insufficient):
                counts[0] += 1
                continue
            # Lower-exponent product already has excess above m+x.
            too_large = 2*((m4-12)*low_num-m4*low_den)-(m4+4*x)
            assert too_large[0]>0 and all(c>=0 for c in too_large), (z,ex)
            counts[1] += 1
    small = 0
    for x0 in range(15,cutoff,2):
        qs = [x0+c for c in OFFSETS]
        for z in range(-38,6):
            m, rem = divmod(3*x0-z,4)
            if rem or m<9 or m%2==0 or x0-m<=4 or (x0-m)%4:
                continue
            small += 1
            for ex in exponents:
                d = prod(q**a for q,a in zip(qs,ex))
                l = prod(geo(q,a) for q,a in zip(qs,ex))
                u = prod((q+1 if a==1 else q) for q,a in zip(qs,ex))
                v = prod((q if a==1 else q-1) for q,a in zip(qs,ex))
                assert (m-3)*u<=m*v or 2*((m-3)*l-m*d)>m+x0
    print('polynomial boxes',counts,'small core/center pairs after 4 divides shift',small)


if __name__=='__main__':
    verify()
