"""Cross-check exclusions independently with finite additive-state closure."""
import residue as r
from math import prod
from itertools import product
from collections import Counter
seen=Counter()
screen=r.screen
def check(f):
    result=screen(f)
    if result!='subgroup' and not result.startswith('excluded at'):return result
    n=prod(w for q,s,w,o in f)
    S=prod(s for q,s,w,o in f if not o)
    c,_,_,bits=r.sd.quick_ranges(tuple((q,w) for q,s,w,o in f))
    holes=set(t for t in range(1,c) if not bits>>t&1)
    # Check the actual gcd obstruction even for odd uncovered values.
    holes={t for t in holes if t%r.gcd(2*n,S)==0}
    for m in range(3,1000,2):
        if S%m or n%m==0:continue
        queue=[-2*n%m]
        reachable=set(queue)
        for x in queue:
            for q,s,w,o in f:
                if o:
                    y=x*q**int(o)%m
                    if y not in reachable:
                        queue.append(y)
                        reachable.add(y)
        holes={t for t in holes if t%m in reachable}
        if not holes:break
    if result=='subgroup':assert not holes
    if holes:
        m=int(result.split()[-1])
        # Direct geometric sums for all powers through a repeat of the pair.
        local=[]
        for q,s,w,o in f:
            a=0
            while q**a<w:a+=1
            vals=set()
            while True:
                v=(pow(q,a,m),((q**(a+1)-1)//(q-1))%m)
                if v in vals:break
                vals.add(v)
                a+=int(o)
            local.append(vals)
        attainable={(prod(y for x,y in t)-2*prod(x for x,y in t))%m for t in product(*local)}
        assert all(t%m not in attainable for t in holes)
    seen[result]+=1
    return result
if __name__=='__main__':
    r.screen=check
    print(r.sample(),seen)
    assert sum(seen.values())==83
