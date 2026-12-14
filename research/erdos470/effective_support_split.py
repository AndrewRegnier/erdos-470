"""Finite-depth Dickson search, with direct complete choices of prime powers."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import prod
from smooth_odd import represented,digit_interval_represents
from factor_design import prime

@lru_cache(20000)
def primes_between(lo,hi):
    return tuple(p for p in range(lo|1,hi+1,2) if prime(p))

def primitive(f):
    n=prod(w for p,w,s in f)
    sig=prod(s for p,w,s in f)
    if sig<2*n:return False
    return all(sig//s*(s-w)<2*(n//p) for p,w,s in f)


def event_cutoff(nf,sf,fixed,opened,left,last,smallest):
    num=nf*prod(p-1 for p in opened)
    den=sf*prod(opened)
    gap=2*num-den
    assert gap
    if gap>0:
        # Only unseen primes can bring this baseline down to one half.
        upper=(2*num*left-1)//gap

        def possible(t):
            low_num,low_den=num,den
            p=max(last+2,t)|1
            for _ in range(left):
                while not prime(p):p+=2
                low_num*=p-1
                low_den*=p
                p+=2
            return 2*low_num<low_den
    else:
        # A proper divisor must lift the baseline above one half. One
        # deleted copy costs at most 1/t instead of 1/(3*t).
        weight=len(opened)+(0 if left else 2)
        upper=(2*den*weight-1)//(-3*gap)
        max_fixed_sigma=max((s for p,w,s in fixed),default=1)

        def possible(t):
            low_n,low_sigma=nf,sf
            max_sigma=max_fixed_sigma
            for p in opened:
                w=p
                while w<t:w*=p
                s=(p*w-1)//(p-1)
                low_n*=w
                low_sigma*=s
                max_sigma=max(max_sigma,s)
            if left:
                return low_sigma<2*low_n
            return low_sigma*(max_sigma-1)<2*low_n*max_sigma

    # Each necessary condition is monotone in the event threshold.
    lo=smallest-1
    hi=upper+1
    while lo+1<hi:
        mid=(lo+hi)//2
        if possible(mid):
            lo=mid
        else:
            hi=mid
    return lo


def finite_search(rank):
    stats=Counter()
    found=set()
    # At each step choose the smallest actual unresolved quantity. Known
    # prime powers tied with an unseen prime cannot occur by unique primes.
    def visit(fixed,opened,left,last,smallest):
        stats['boxes']+=1
        nf=prod(w for p,w,s in fixed)
        sf=prod(s for p,w,s in fixed)
        if not opened and not left:
            if primitive(fixed):
                code=tuple(sorted((p,w) for p,w,s in fixed))
                assert code not in found
                found.add(code)
            return
        if sf>=2*nf:return
        upper=event_cutoff(nf,sf,fixed,opened,left,last,smallest)
        if upper<smallest:return
        for index,p in enumerate(opened):
            w=p
            while w<=upper:
                if w>=smallest:
                    sig=(p*w-1)//(p-1)
                    visit(fixed+((p,w,sig),),opened[:index]+opened[index+1:],left,last,w)
                w*=p
        if left:
            # New primes are ordered. Same prime's own exponent may be one.
            for p in primes_between(max(last+2,smallest),upper):
                visit(fixed,opened+(p,),left-1,p,p)
    visit((),(),rank,1,1)
    print('rank',rank,'states',dict(stats),'primitive nondeficient',len(found),flush=True)
    return found

if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('ranks',type=int,nargs='+')
    args=cli.parse_args()
    for r in args.ranks:
        hits=finite_search(r)
        for f in hits:
            ds=[1]
            for p,w in f:
                powers=[1]
                while powers[-1]<w:powers.append(powers[-1]*p)
                ds=[v*d for d in ds for v in powers]
            n=max(ds)
            e=sum(ds)-2*n
            if e:
                weights=sorted(d for d in ds if d<n and d<=e)
                if e<=1000000:
                    bits=1
                    mask=(1<<(e+1))-1
                    for v in weights:
                        bits=(bits|(bits<<v))&mask
                    if (bits>>e)&1:continue
                factors=[]
                for p,w in f:
                    a=0
                    while w>1:
                        w//=p
                        a+=1
                    factors.append((p,a))
                if not digit_interval_represents(factors,n,e) and not represented(weights,e,budget=500000):
                    raise RuntimeError(('unresolved subset sum',n,f,e))
