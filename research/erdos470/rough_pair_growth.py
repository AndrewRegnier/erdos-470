"""Concrete two-degree interval from disjoint prime and semiprime choices."""
from bisect import bisect_right
from itertools import combinations
from math import gcd,prod
from factor_design import prime
from rough_pair_digits import pair_seed

def grow(groups, step, width, target):
    """Adjoin disjoint pairs in the same residue class, measuring width in steps."""
    pairs=[]
    while width<target:
        best=None
        for group in groups:
            for i,a in enumerate(group):
                j=bisect_right(group,a+step*(width+1))-1
                if j>i:
                    b=group[j]
                    gain=(b-a)//step
                    if best is None or gain>best[0]:
                        best=(gain,a,b,group)
        if best is None:break
        gain,a,b,group=best
        assert b-a==gain*step and 0<gain<=width+1
        group.remove(a)
        group.remove(b)
        pairs.append((a,b))
        width+=gain
    return pairs,width

def demo(P):
    primes=[p for p in range(P,2*P) if prime(p)]
    buffer=primes[::4]
    pool=[p for i,p in enumerate(primes) if i%4]
    best=None
    for h in range(2,64,2):
        units=pool[:h-1]
        if len(units)!=h-1 or any(gcd(p,h)>1 for p in units):continue
        remaining=set(pool[h-1:])
        pairs=[]
        for p in sorted(remaining):
            if p in remaining and p+h in remaining:
                remaining.remove(p)
                remaining.remove(p+h)
                pairs.append((p,p+h))
        groups=[sorted(p for p in remaining if p%h==c) for c in range(h)]
        more,width=grow(groups,h,len(pairs),2*P+sum(units)//h+1)
        width=h*width-sum(units)
        if best is None or width>best[0]:best=(width,h,units,pairs+more)
    width,h,units,prime_pairs=best
    residues={0}
    for p in units:residues|={(v+p)%h for v in residues}
    assert len(residues)==h and width>0
    semis=sorted(p*q for p,q in combinations(pool,2))
    semi_pairs,width=grow([semis],1,width,4*P*P)
    assert width>=4*P*P
    radius=sum(a for a,b in prime_pairs+semi_pairs)+sum(units)
    vals=[v for ab in prime_pairs+semi_pairs for v in ab]+units
    assert len(set(vals))==len(vals)
    assert sum(vals)==2*radius+width
    print('P',P,'band',len(primes),'buffer',len(buffer),'h',h,'prime pairs',len(prime_pairs),
          'semiprime pairs',len(semi_pairs),'radius',radius,'width',width,flush=True)
    return radius,width

if __name__=='__main__':demo(1024)
