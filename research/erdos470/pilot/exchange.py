"""Small exact controls for exchange.md. Standard Python, assertions on."""
from itertools import combinations,product
from math import prod,comb
from collections import Counter
assert __debug__

def digits(ps):
    sums=[1+p+p*p for p in ps]
    # A shared unmarked prime is allowed.
    m=prod(sums)*prod(ps)**2
    for p,r in zip(ps,(19,61,307,1723,3541,5113)):
        assert all(z%i for z in (p,r) for i in range(2,int(z**0.5)+1))
        assert r not in ps
        assert all(z%p for z in sums)
        assert (1+p+p*p)%r==0 and sum(z%r==0 for z in sums)==1
    groups={}
    weights=set()
    for choices in product(range(4),repeat=len(ps)):
        I=tuple(i for i,c in enumerate(choices) if c)
        if not I: continue
        t=prod((1,s,p,p*p)[c] for p,s,c in zip(ps,sums,choices))
        assert m%t==0 and t not in weights
        weights.add(t)
        groups.setdefault(I,[0,0])[sum(c>=2 for c in choices)%2]+=t
    assert all(a==b+1 for a,b in groups.values())
    assert len(groups)==2**len(ps)-1
    reachable=1
    for a,b in groups.values(): reachable|=reachable<<(a-b)
    assert reachable==(1<<(len(groups)+1))-1
    print('distinct weights',len(weights),'interval width',len(groups),'baseline',sum(b for a,b in groups.values()))

def layers(ps,es):
    Q=prod(p**a for p,a in zip(ps,es))
    k=len(ps)
    # Check every transition from the starting threshold, including left limits.
    cs=[max(1,a-2) for a in es]
    start=max(p*q for p,q in combinations([p**c for p,c in zip(ps,cs)],2))
    tests={start,2*Q}
    paths={}
    for i,j in combinations(range(k),2):
        v=[0]*k
        v[i],v[j]=cs[i],cs[j]
        seq=[ps[i]**cs[i]*ps[j]**cs[j]]
        for h in [i,j]+[t for t in range(k) if t not in (i,j)]:
            while v[h]<es[h]-(h in (i,j)):
                v[h]+=1
                seq.append(seq[-1]*ps[h])
        assert seq[-1]*ps[i]*ps[j]==Q
        paths[i,j]=seq
        for b in seq:
            tests.update((b-1,b))
    peak=0
    for y in sorted(tests):
        if y<start: continue
        counts=Counter()
        for (i,j),seq in paths.items():
            b=max(t for t in seq if t<=y)
            assert b%(ps[i]**cs[i])==b%(ps[j]**cs[j])==0 and Q%b==0
            assert b==seq[-1] or b*max(ps)>y
            assert Q//b%ps[i]==Q//b%ps[j]==0
            counts[b]+=1
        peak=max(peak,max(counts.values()))
        assert peak<=3 and 3*len(counts)>=comb(k,2)
    return len(tests),peak

if __name__=='__main__':
    # Φ3(7)=3·19 and Φ3(13)=3·61 share 3. The others have private factors.
    digits([7,13,17,41,59,71])
    rows=[layers((3,5,7,11,13),es) for es in product(range(2,5),repeat=5)]
    print('exponent vectors',len(rows),'peak multiplicity',max(b for a,b in rows))
    for L in range(2,10001):
        assert 100*L**2-L-2>2*L*(4*L+3)
        assert 2*L*(L+2)+2*L+2<50*L**2
        assert comb(100*L,2)>600*L**2
        assert 600*L**2-2*L-(L+2)*L>44*L*(L+1)
