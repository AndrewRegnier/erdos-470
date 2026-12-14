"""All positive exponents and prime allocations at a fixed affine-tail size."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import prod
from affine_gap_all_powers import geo
from affine_gap_search import OFFSETS, sum_divisors
from factor_design import prime


def scan(m, size, groups=None):
    assert m >= 9 and m % 2 and sum_divisors(m) == 2*m-6 and size >= 2
    counts = Counter()
    hits = []
    step = 12 if m%3 == 0 else 4

    def visit(ps, ex, free, remaining, lower, excess):
        counts['boxes'] += 1
        pw = [p**a for p,a in zip(ps,ex)]
        sums = [geo(p,a) for p,a in zip(ps,ex)]
        n = m*prod(pw)
        sigma = (2*m-6)*prod(sums)
        d = 2*n-sigma
        if d <= 0:
            if not remaining and -d == excess:
                hits.append((n,excess))
            # Adjoining a new prime adds sigma to its multiple of the old excess.
            # Incrementing a present exponent adds the divisor sum of the other part.
            if remaining:
                assert sigma > excess
            else:
                assert all(sigma//v > excess for v in sums)
            return
        u = (2*m-6)*prod(p if i in free else sums[i] for i,p in enumerate(ps))
        v = 2*m*prod(p-1 if i in free else pw[i] for i,p in enumerate(ps))
        if u*lower**remaining <= v*(lower-1)**remaining:
            return
        if remaining and u<v:
            if remaining == 1:
                # At the final prime's minimum exponent one the excess is
                # sigma-d*q. Higher exponents cannot rescue an overshoot.
                low_q = max(lower, sigma//d - (excess*v+n*2*(v-u)-1)//(n*2*(v-u)))
                high_q = (v-1)//(v-u)
                if low_q>high_q:
                    return
                if high_q-low_q<32 or not free:
                    for q in range(low_q|1,high_q+1,2):
                        if prime(q):
                            visit(ps+(q,),ex+(1,),free|{len(ps)},0,q+1,excess)
                    return
            else:
                cap = (remaining*v-1)//(v-u)
                for q in range(lower|1,cap+1,2):
                    if u*q**remaining<=v*(q-1)**remaining:
                        break
                    if prime(q):
                        visit(ps+(q,),ex+(1,),free|{len(ps)},remaining-1,q+1,excess)
                return
        assert free
        j = min(free,key=lambda i:pw[i]*ps[i])
        visit(ps,ex,free-{j},remaining,lower,excess)
        raised = list(ex)
        raised[j] += 1
        visit(ps,tuple(raised),free,remaining,lower,excess)

    def default_groups():
        for s in range(max(8,step),size*m//3-m+3,step):
            counts['shifts'] += 1
            near = tuple(m+s+c for c in OFFSETS if prime(m+s+c))
            for k in range(min(size,len(near))+1):
                for ps in combinations(near,k):
                    yield 2*m+s, ps

    for excess, ps in default_groups() if groups is None else groups:
        k = len(ps)
        visit(ps,(1,)*k,set(range(k)),size-k,excess+1,excess)
    for n,e in hits:
        assert sum_divisors(n)==2*n+e
    print('finished',m,size,dict(counts),'hits',hits,flush=True)


if __name__ == '__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('core',type=int)
    cli.add_argument('size',type=int)
    args=cli.parse_args()
    scan(args.core,args.size)
