"""Certify divisor intervals and minimal sets of exponent constraints."""
from itertools import combinations,product
from math import prod,gcd
from collections import Counter
from squareall import rows
from squarerelay import sums
import json
assert __debug__

def certify(L):
    m=prod(L)**2
    ds=sorted(prod(t) for t in product(*[(1,p,p*p) for p in L]))
    assert ds.pop()==m and m>25000000
    T=sum(ds)
    I=sums(ds)
    c,r=next((l,r) for l,r in I if l<=T//2<=r)
    W=r-c+1
    G=max(l-v for (_,v),(l,_) in zip(I,I[1:]))
    assert r==T-c and c<=400 and 5*W>=2*m and 4<=G<=16
    assert all(v>l for l,v in I)
    for p in L:
        w=W
        for d in sorted([m]+[p**3*t for t in ds if t%p and t<m//p**2]):
            assert d<=w
            w+=d
        assert 3*(w-W)>=p*m
    holes=[e for e in range(1,c) if not any(l<=e<=v for l,v in I)]
    forms=[]
    for k in range(1,len(L)+1):
        for F in combinations(L,k):
            g=gcd(m,prod(p*p+p+1 for p in F))
            if any(e%g==0 for e in holes):continue
            assert m>7000*(g+800)
            forms.append(dict(forced=F,g=g,min_tail=(g+G-1)//G))
    return dict(seed=L,c=c,G=G,forms=forms)

if __name__=='__main__':
    data=[certify(L) for a,b in [([3],11),([],5)] for L,_ in rows(a,b)]
    print(len(data),Counter(len(x['forms'][0]['forced']) if x['forms'] else None for x in data))
    print(sum(len(x['forms']) for x in data))
    print(max((f['min_tail'],x['seed'],x['G'],f['g']) for x in data for f in x['forms']))
    print(next(x for x in data if x['forms'])['forms'][0])
    with open('fringe-data.json','w') as out:json.dump(data,out)
