"""Certify equal-difference prime pairs and their product divisor digits."""
from collections import defaultdict
from itertools import combinations,product
from math import comb,prod
from argparse import ArgumentParser
from factor_design import prime

def pair_seed(values,P):
    assert len(values)>=4 and len(set(values))==len(values)
    assert all(P<=v<2*P for v in values)
    d=len(values)
    cap=(4*P+d-1)//d
    bins=defaultdict(list)
    for a,b in zip(values[::2],values[1::2]):
        if b-a<=cap:bins[b-a].append((a,b))
    h,pairs=max(bins.items(),key=lambda item:len(item[1]))
    # At most P/cap pair gaps exceed cap; the pairs do not overlap.
    assert len(pairs)*cap>=d//2-P//(cap+1)
    return h,pairs

def tile(ps,h,degree):
    base=width=0
    for js in combinations(range(len(ps)),degree):
        # The difference between the two parity classes equals h^degree.
        total=prod(2*ps[j]+h for j in js)
        difference=h**degree
        base+=(total-difference)//2
        width+=difference
    return base,width

def check():
    P=1024
    values=[q for q in range(P,2*P) if prime(q)]
    h,pairs=pair_seed(values,P)
    ps=[p for p,q in pairs]
    assert all(prime(p) and prime(p+h) for p in ps)
    print('band',P,'support',len(values),'common difference',h,'disjoint pairs',len(ps))
    for r in (2,3,4):
        bases=ps[:r]
        low,span=0,0
        seen=set()
        for j in range(1,r+1):
            b,w=tile(bases,h,j)
            low+=b
            span+=w
            for js in combinations(range(r),j):
                sums=[0,0]
                for mask in product((0,1),repeat=j):
                    v=prod(bases[i]+h*bit for i,bit in zip(js,mask))
                    assert v not in seen
                    seen.add(v)
                    sums[(j-sum(mask))%2]+=v
                assert sums[0]-sums[1]==h**j
        assert 2*low+span==prod(1+2*p+h for p in bases)-1
        assert span==(h+1)**r-1
    # Direct subset-sum on the abstract choices; the large offset cancels.
    r=len(ps)
    assert r>=h-1
    top=0
    for j in range(1,r+1):
        step=h**(j-1)
        assert step<=top+1
        top+=comb(r,j)*step
    assert h*top==(1+h)**r-1
    print('full progression terms',top+1,'proper divisor weights',3**r-1)

if __name__=='__main__':check()
