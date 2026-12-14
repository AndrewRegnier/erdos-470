"""Classify every power of one fresh prime using a finite graph of divisor sums."""
from argparse import ArgumentParser
from math import gcd

from factor_design import divisors, prime


def subset_mask(weights):
    bits=1
    for v in weights:
        bits |= bits<<v
    return bits


def classify(m,q):
    if m<1 or gcd(m,q)!=1 or not prime(q):
        raise ValueError("need a positive core and a fresh prime")
    ds=sorted(divisors(m))
    s=sum(ds)
    proper=subset_mask(ds[:-1])
    digits=proper | (proper<<m)
    cap=(s-1)//(q-1)
    # Closure is reached at depth at most cap, since zero is reachable at all depths.
    reached={0}
    frontier={0}
    depth=0
    while frontier:
        if any(h<=m and (proper>>(m-h))&1 for h in frontier):
            pseudo=depth
            break
        new=set()
        for h in frontier:
            # q*j-h must be an attainable digit in [0,s].
            for j in range((h+q-1)//q,min(cap,(s+h)//q)+1):
                if j not in reached and (digits>>(q*j-h))&1:
                    new.add(j)
        frontier=new
        reached.update(new)
        depth+=1
    else:
        pseudo=None
    first=None
    if s*q>2*m*(q-1):
        excess=s-2*m
        first=0
        while excess<=0:
            excess=q*excess+s
            first+=1
    return first,pseudo,cap


def direct(m,q,a):
    n=m*q**a
    ds=divisors(n)
    proper=[d for d in ds if d<n]
    return sum(proper)>n,bool((subset_mask(proper)>>n)&1)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("core",type=int,nargs="?")
    p.add_argument("prime",type=int,nargs="?")
    p.add_argument("--cross-check",action="store_true")
    args=p.parse_args()
    if args.cross_check:
        checked=0
        for m in range(1,120):
            for q in (2,3,5,7,11,13):
                if gcd(m,q)>1:
                    continue
                first,pseudo,cap=classify(m,q)
                for a in range(6):
                    if m*q**a>40000:
                        break
                    assert direct(m,q,a)==(first is not None and a>=first,pseudo is not None and a>=pseudo)
                    checked+=1
        print("direct finite subset checks",checked)
    if args.core is not None:
        print("first abundant exponent, first pseudoperfect exponent, carry cap",classify(args.core,args.prime))
