"""Exact parity and square-class filters at the first possible support sizes."""
from collections import Counter
from itertools import combinations
from math import prod, gcd
from flint import fmpz
from fifteen_tail_parities import feasible


def exact_box(ps,even,t,counts):
    ex=tuple(2 if p in even else 1 for p in ps)
    def descend(ex,free):
        counts['exact exponent boxes']+=1
        powers=tuple(p**a for p,a in zip(ps,ex))
        sums=tuple((p*w-1)//(p-1) for p,w in zip(ps,powers))
        a,b=4*prod(sums),5*prod(powers)
        if a>=b:
            if a-b==t: raise RuntimeError(('arithmetic hit',ps,ex))
            assert all(a//v>t for v in sums)
            return
        upper=4*prod(p if i in free else sums[i] for i,p in enumerate(ps))
        den=5*prod(p-1 if i in free else powers[i] for i,p in enumerate(ps))
        if upper<=den:return
        j=min(free,key=lambda i:powers[i]*ps[i]**2)
        descend(ex,free-{j})
        nxt=list(ex)
        nxt[j]+=2
        descend(tuple(nxt),free)
    descend(ex,set(range(len(ps))))


def visit(rank,budget):
    counts=Counter()
    examples={}
    for s in range(12,5*rank-15+3,12):
        t=(30+s)//6
        def trial(ps):
            counts['supports']+=1
            for count in range(budget+1):
                for even in combinations(ps,count):
                    odd=tuple(p for p in ps if p not in even)
                    b=prod(odd)
                    d=4*prod(p+1 for p in odd)
                    # Both b and every prime in the square part divide k.
                    # For the three boundary ranks only shift 12 survives.
                    if gcd(d,prod(ps)*5)!=1:
                        assert t==7
                        continue
                    counts['compatible parity patterns']+=1
                    # 5*b*z² = -t (mod d); 5*b is a unit.
                    residue=(-t*pow(5*b,-1,d))%d
                    if residue%8!=1:continue
                    counts['two-adic survivors']+=1
                    if any(pow(residue,(int(p)-1)//2,int(p))!=1
                           for p,_ in fmpz(d).factor() if p!=2):
                        continue
                    counts['quadratic survivors']+=1
                    examples.setdefault('quadratic',(s,ps,even))
                    exact_box(ps,even,t,counts)
            return False
        feasible(rank,budget,s,trial)
    print(rank,budget,dict(counts),examples,flush=True)

if __name__=='__main__':
    for r,h in ((13,2),(14,1),(18,0)):
        visit(r,h)
