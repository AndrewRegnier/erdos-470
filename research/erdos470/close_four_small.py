"""All cluster completions of the small failed-width 105 prefix, with no exponent bound."""
from collections import Counter
from itertools import combinations
from math import gcd, prod
from anchor105_equation import prime
from smooth_odd import interval_represents, digit_interval_represents, divisors_below, represented


def verify(wider=False):
    # If P<410000 and the first width fails then m<P+41.
    # Multiplicativity at 105 gives 35u-32*sigma(u)=1.
    bound=410040//105
    sig=[0]*(bound+1)
    for d in range(1,bound+1):
        for v in range(d,bound+1,d):
            sig[v]+=d
    assert [105*u for u in range(1,bound+1,2) if gcd(u,105)==1 and 35*u-32*sig[u]==1]==[1155]
    assert all(sum(prime(q) for q in range(P,5*P//4+1,2))<4
               for P in range(31,47,2) if prime(P))
    counts=Counter()
    limit=lambda P: 3*P//2 if wider else 5*P//4
    def traverse(m,core,lower,upper):
        sigma=prod(p+1 for p,_ in core)
        assert sigma==sum(d for d in range(1,m+1) if m%d==0)
        def visit(ps,ex,free):
            counts['boxes']+=1
            powers=[p**a for p,a in zip(ps,ex)]
            sums=[(p*w-1)//(p-1) for p,w in zip(ps,powers)]
            n=m*prod(powers)
            s=sigma*prod(sums)
            if s>=2*n:
                fs=core+tuple(zip(ps,ex))
                e=s-2*n
                if e and not interval_represents(fs,n,s,e) and not digit_interval_represents(fs,n,e):
                    ds=divisors_below(fs,min(e,n-1),80000)
                    assert ds is not None and represented(ds,e),(ps,ex,n,e)
                counts['nondeficient minima']+=1
                return
            upper=sigma*prod(p if i in free else sums[i] for i,p in enumerate(ps))
            den=m*prod(p-1 if i in free else powers[i] for i,p in enumerate(ps))
            if upper<=2*den:return
            j=min(free,key=lambda i:ps[i]*powers[i])
            visit(ps,ex,free-{j})
            raised=list(ex);raised[j]+=1
            visit(ps,tuple(raised),free)
        for P in range(lower,upper+1,2):
            if not prime(P):continue
            later=[q for q in range(P+2,limit(P)+1,2) if prime(q)]
            for rest in combinations(later,3):
                if wider and 4*rest[-1]<=5*P:continue
                counts['supports']+=1
                visit((P,)+rest,(1,1,1,1),set(range(4)))
    if wider:traverse(105,((3,1),(5,1),(7,1)),31,45)
    traverse(1155,((3,1),(5,1),(7,1),(11,1)),1115,1539)
    print('complete',dict(counts),'open 0')


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wider',action='store_true',help='check the complementary band 5P/4 < Q ≤ 3P/2')
    verify(parser.parse_args().wider)
