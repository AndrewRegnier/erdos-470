"""For a fixed deficiency-six core, search all shifts and all four exponents."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import gcd, prod
from flint import fmpz
from affine_gap_search import OFFSETS, sum_divisors

def geo(p,a):
    return (p**(a+1)-1)//(p-1)

def scan(m):
    assert m>=9 and m%2 and sum_divisors(m)==2*m-6
    counts=Counter()
    def fixed(ps,ex,free,target):
        counts['fixed boxes']+=1
        A=(m-3)*prod(geo(p,a) for p,a in zip(ps,ex))
        B=m*prod(p**a for p,a in zip(ps,ex))
        if A>=B:
            # On any exponent increment the new excess is p times
            # the old excess plus (m-3) times the other three digit totals.
            assert (m-3)*min(ps)>target
            if A-B==target:
                print('witness tuple',m,target,ps,ex,flush=True)
                raise RuntimeError('candidate requires direct and Lean verification')
            return
        ua,ub=m-3,m
        for j,(p,a) in enumerate(zip(ps,ex)):
            if j in free: ua*=p;ub*=p-1
            else: ua*=geo(p,a);ub*=p**a
        if ua<=ub:return
        j=min(free,key=lambda j:ps[j]**(ex[j]+1))
        fixed(ps,ex,free-{j},target)
        new=list(ex);new[j]+=1
        fixed(ps,tuple(new),free,target)
    def near(ps,ex,free,s):
        counts['near boxes']+=1
        A=(m-3)*prod(geo(p,a) for p,a in zip(ps,ex))
        B=m*prod(p**a for p,a in zip(ps,ex))
        U,V=m-3,m
        for j,(p,a) in enumerate(zip(ps,ex)):
            if j in free:U*=p;V*=p-1
            else:U*=geo(p,a);V*=p**a
        # Sums of the three reciprocal primes lie strictly below 3/m.
        assert B>A and V>U
        target=m+s//2
        lo=max(2*m+s+1, A//(B-A) - (target*V+B*(V-U)-1)//(B*(V-U)))
        hi=U//(V-U)+1
        if hi<lo:return
        if hi-lo<48:
            for q in range(lo|1,hi+1,2):
                if fmpz(q).is_prime():
                    counts['explicit far primes']+=1
                    fixed(ps+(q,),ex+(1,),free|{3},target)
            return
        j=min(free,key=lambda j:ps[j]**(ex[j]+1))
        near(ps,ex,free-{j},s)
        new=list(ex);new[j]+=1
        near(ps,tuple(new),free,s)
    step=12 if m%3==0 else 4
    for s in range(8 if step==4 else 12,m,step):
        if 3*m*(2*m+s)+m*(m+s-2)<=3*(m+s-2)*(2*m+s):
            break
        counts['shifts']+=1
        primes=[m+s+c for c in OFFSETS if fmpz(m+s+c).is_prime() and gcd(m,m+s+c)==1]
        for ps in combinations(primes,3):
            counts['triples']+=1
            near(ps,(1,1,1),{0,1,2},s)
    print('finished',m,dict(counts),'open 0',flush=True)

if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('cores',nargs='*',type=int,default=[315,1155,815634435])
    for m in cli.parse_args().cores:scan(m)
