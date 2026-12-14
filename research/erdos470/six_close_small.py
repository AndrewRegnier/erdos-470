"""Close-six support replay at m=1155. The radius is checked for each support."""
from collections import Counter
from itertools import combinations
from math import prod
from five_tail_small import M,SIGMA,prime
from smooth_odd import divisors_below,represented

def verify():
    T=SIGMA-M
    W=T-36
    stats=Counter()
    for p in range(M-40,2*M,2):
        if not prime(p):continue
        larger=[u for u in range(p+2,26*p//25+1,2) if prime(u)]
        for more in combinations(larger,5):
            ps=(p,)+more
            if SIGMA*prod(ps)<=2*M*prod(u-1 for u in ps):continue
            stats['supports']+=1
            q=ps[-1]
            h=q-p
            j=max(0,(p-W+h-2)//h)
            radius=18*(1+p+q)+p*j
            assert j<=W and h<=W+1 and T*(1+p+q)-2*radius>=2*q
            assert 6*T*p**3>(2*p*p+2*radius)*q*q
            assert 2*p**6<3*(p-1)**6 and M*p**6>2*radius
            stack=[(ps,set(range(6)))]
            while stack:
                pw,free=stack.pop()
                stats['boxes']+=1
                sums=[(u*w-1)//(u-1) for u,w in zip(ps,pw)]
                n=M*prod(pw)
                excess=SIGMA*prod(sums)-2*n
                if excess>=0:
                    if 0<excess<radius:
                        stats['small excess checks']+=1
                        # The bounded divisor list is exact below the excess.
                        factors=[(u,1) for u in (3,5,7,11)]
                        for u,w in zip(ps,pw):
                            a=0
                            while w>1:
                                w//=u
                                a+=1
                            factors.append((u,a))
                        ds=divisors_below(factors,excess,100000)
                        assert ds is not None and represented(ds,excess),(ps,pw,excess)
                    continue
                num=SIGMA*prod(u if i in free else sums[i] for i,u in enumerate(ps))
                den=2*M*prod(u-1 if i in free else pw[i] for i,u in enumerate(ps))
                if num<=den:continue
                i=min(free,key=lambda j:pw[j]*ps[j])
                stack.append((pw,free-{i}))
                raised=list(pw)
                raised[i]*=ps[i]
                stack.append((tuple(raised),free))
    print(dict(stats),flush=True)

if __name__=='__main__':verify()
