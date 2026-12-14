"""First admissible tail ranks for the excess-90 and excess-102 gaps of 105."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import islice
from math import prod,gcd
from factor_design import prime
from fifteen_thirteen import least_admissible,exact_power
from affine_gap_search import sum_divisors

def scan(t,rank):
    assert t in (15,17)
    e=6*t
    # At excess 90 prime 73 also preserves the hole to every exponent.
    # Both 17 and 73 are larger than t, but 17 already fills 90 on its own.
    lo=73 if t==15 else 103
    obstacle=21 if t==15 else 5*7*17
    counts=Counter()
    @lru_cache(150000)
    def following(start):
        q=start|1
        while not ((q>e or (t==15 and q==73)) and prime(q)):q+=2
        return q
    def primes(start):
        while True:
            p=following(start)
            yield p
            start=p+2
    @lru_cache(150000)
    def tail(start,r):
        seq=tuple(islice(primes(start),r))
        return prod(seq),prod(p-1 for p in seq)
    def hit(ps,powers):
        k=prod(powers)
        assert 32*sum_divisors(k)==35*k+t
        n=105*k
        bits=1
        for d in range(1,e+1):
            if n%d==0:bits|=bits<<d
        assert not (bits>>e)&1
        raise RuntimeError(('odd weird witness',n,e,ps,powers))
    def visit(ps,pw,sums,free,unknown,A,B,U,V):
        counts['boxes']+=1
        if A>=B:
            if not unknown and A-B==t:hit(ps,pw)
            assert A>t and all(A//s>t for s in sums)
            return
        low=ps[-1]+2
        forbidden=obstacle*prod(ps)
        if unknown:
            if not free:
                counts['fixed prefix equations']+=1
                D=B-A
                q,rem=divmod(A-t,D)
                if not rem and q>=low and following(q)==q:hit(ps+(q,),pw+(q,))
                q=A//D+1
                coefficient=B-q*D
                if q>=low and coefficient>0 and following(q)==q:
                    w,rem=divmod(A+t*(q-1),coefficient)
                    if not rem and exact_power(w,q,q*q):hit(ps+(q,),pw+(w,))
                return
            q=following(low)
            if U*q<=V*(q-1):return
            if U<V:
                lower=max(low,(A-t+B-A-1)//(B-A))
                upper=(V-1)//(V-U)
                q=following(lower)
                if q>upper:return
                if following(q+2)>upper:
                    if any(sums[i]%q==0 for i in range(len(ps)) if i not in free):return
                    w,s=least_admissible(q,q,q+1,forbidden*q)
                    # Any old minimum newly blocked by q is still a sound
                    # lower corner. It must be rejected if later frozen.
                    visit(ps+(q,),pw+(w,),sums+(s,),free|{len(ps)},False,A*s,B*w,U*q,V*(q-1))
                    return
        else:
            if U<=V:return
            if len(free)==1:
                i=next(iter(free))
                p=ps[i]
                a,b=A//sums[i],B//pw[i]
                coef=a*p-b*(p-1)
                if coef>0:
                    w,rem=divmod(a+t*(p-1),coef)
                    if not rem and exact_power(w,p,pw[i]):
                        hit(ps,pw[:i]+(w,)+pw[i+1:])
                return
        i=min(free,key=lambda j:ps[j]*pw[j])
        p=ps[i]
        if gcd(sums[i],forbidden)==1:
            visit(ps,pw,sums,free-{i},unknown,A,B,U//p*sums[i],V//(p-1)*pw[i])
        w,s=least_admissible(p,pw[i]*p,p*sums[i]+1,forbidden)
        visit(ps,pw[:i]+(w,)+pw[i+1:],sums[:i]+(s,)+sums[i+1:],free,unknown,
              A//sums[i]*s,B//pw[i]*w,U,V)
    def prefixes(ps,start,r,U,V):
        if r==1:
            counts['prefixes']+=1
            forbidden=obstacle*prod(ps)
            vals=[least_admissible(p,p,p+1,forbidden) for p in ps]
            pw=tuple(w for w,s in vals)
            sums=tuple(s for w,s in vals)
            visit(ps,pw,sums,set(range(len(ps))),True,32*prod(sums),35*prod(pw),U,V)
            return
        for p in primes(start):
            x,y=tail(p,r)
            if U*x<=V*y:return
            prefixes(ps+(p,),p+2,r-1,U*p,V*(p-1))
    # Finiteness for this enumeration needs that the r-2 smallest primes cannot saturate.
    x,y=tail(lo,rank-2)
    if 32*x>=35*y:
        print("not enumerated: final-two-prime prefix is already saturable",t,rank)
        return
    prefixes((),lo,rank,32,35)
    print('complete',t,rank,dict(counts),flush=True)
if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('target',type=int)
    cli.add_argument('ranks',type=int,nargs='+')
    args=cli.parse_args()
    for r in args.ranks:scan(args.target,r)
