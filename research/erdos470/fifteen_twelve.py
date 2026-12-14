"""Decide the intrinsic affine gap for core 15 and exactly twelve tail primes."""
from collections import Counter
from math import prod
from affine_gap_all_powers import geo
from factor_design import prime


def eligible(bound):
    q=bound|1
    while True:
        if (q in (29,31) or q>42) and prime(q):
            yield q
        q+=2


def verify():
    from itertools import islice
    counts=Counter()
    hits=[]

    def reaches(ps):
        return 4*prod(ps)>5*prod(p-1 for p in ps)

    all_large = [p for p in range(37,103) if prime(p)]
    assert len(all_large)>=12 and not reaches(all_large[:12])
    assert not reaches(tuple(islice(eligible(29),11)))

    def box(ps,ex,free):
        counts['exponent boxes']+=1
        powers = tuple(p**a for p,a in zip(ps,ex))
        sums = tuple(geo(p,a) for p,a in zip(ps,ex))
        # For the target 4*sigma(k)=5*k+7 neither 5, 7 nor
        # a tail prime can divide any fixed prime-power divisor sum.
        if any(any(sums[i]%r==0 for r in (5,7)+ps)
               for i in range(len(ps)) if i not in free):
            return
        delta=4*prod(sums)-5*prod(powers)
        if delta>=0:
            if delta==7:
                hits.append((ps,ex))
            # An exponent increment sends delta to p*delta+4*sigma(other).
            assert all(4*prod(sums)//v>7 for v in sums)
            return
        upper=4*prod(p if i in free else sums[i] for i,p in enumerate(ps))
        lower=5*prod(p-1 if i in free else powers[i] for i,p in enumerate(ps))
        if upper<=lower:return
        j=min(free,key=lambda i: powers[i]*ps[i])
        box(ps,ex,free-{j})
        new=list(ex);new[j]+=1
        box(ps,tuple(new),free)

    def supports(ps,start,r):
        if not r:
            counts['supports']+=1
            box(ps,(1,)*len(ps),set(range(len(ps))))
            return
        for p in eligible(start):
            smallest=tuple(islice(eligible(p),r))
            if not reaches(ps+smallest): break
            supports(ps+(p,),p+2,r-1)
    supports((),29,12)
    print(dict(counts),'hits',hits,flush=True)


if __name__=='__main__': verify()
