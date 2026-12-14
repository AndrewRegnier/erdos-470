"""Check signed identities, disjointness, and interval lifting. Python 3."""
from itertools import product,combinations
from math import prod,isqrt,gcd
assert __debug__
def prime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def make(v,a,used):
    block=[]
    for p in range(3,10000,2):
        if not prime(p):continue
        s=sum(p**i for i in range(a+1))
        if s%v:continue
        r=s//v
        if r<=1 or gcd(r*p,prod(used))!=1:continue
        used.append(r*p**a)
        block.append((p,a,r))
        if len(block)==v:return block
    raise ValueError((v,a))
def unit(b):
    terms=[]
    v=len(b)
    for j in range(v):
        mult=[1]
        for i in range(v):
            p,a,r=b[(i+j)%v]
            terms.extend((-1)**i*r*t for t in mult)
            mult=[t*p**k for t in mult for k in range(1,a+1)]
    terms.extend((-1)**v*t for t in mult)
    assert sum(terms)==1 and len(set(map(abs,terms)))==len(terms)
    return terms
def expand(blocks):
    terms=[unit(b) for b in blocks]
    used=set()
    A=W=0
    for size in range(1,len(terms)+1):
        for group in combinations(terms,size):
            z=[prod(v) for v in product(*group)]
            assert sum(z)==1
            A+=sum(-u for u in z if u<0)
            W+=1
            for u in z:
                assert abs(u) not in used
                used.add(abs(u))
    assert W==2**len(terms)-1
    return used,A,W
def ds(n):
    return [i for i in range(1,n+1) if n%i==0]
def runs(weights):
    bits=1
    for w in weights:bits|=bits<<w
    return bits
def covers(bits,A,W):
    return (bits>>A)&((1<<(W+1))-1)==(1<<(W+1))-1
if __name__=='__main__':
    count=0
    for v,a in [(1,2),(2,1),(3,2),(4,1),(5,4),(6,1),(7,2),(8,1),(10,1),(12,1)]:
        U=[]
        block=make(v,a,U)
        z=unit(block)
        assert all(prod(U)%abs(t)==0 for t in z)
        count+=len(z)
    print('single block terms',count)
    U=[]
    bs=[make(v,a,U) for v,a in [(2,1),(3,2),(4,1),(1,2)]]
    weights,A,W=expand(bs)
    assert all(prod(U)%t==0 for t in weights)
    print('joint terms',len(weights),'width',W)
    # Two blocks, both with divisor sums twice their retained factors.
    bs=[[(5,1,3),(13,1,7)],[(37,1,19),(61,1,31)]]
    weights,A,W=expand(bs)
    assert covers(runs(weights),A,W)
    print('bitset interval',A,A+W)
    # Full divisor sums need not have gaps bounded by the largest base.
    new=sorted(set(ds(105))-set(ds(21)))
    B=runs(new)
    gaps=[i for i in range(B.bit_length()) if B>>i&1]
    assert max(y-x for x,y in zip(gaps,gaps[1:]))==50>7**2
    print('rejected shortcut',new)
    # Cyclic paths at every possible transition.
    k=0
    for primes in [(3,5,7),(11,13,17,19,23),(3,7,13,29,41,73)]:
        Q=prod(primes)
        paths=[]
        for j in range(len(primes)):
            order=primes[j:]+primes[:j]
            paths.append([prod(order[:i]) for i in range(1,len(primes))])
        for y in sorted({max(primes),Q}|{t+d for row in paths for t in row for d in (-1,0) if t+d>=max(primes)}):
            chosen={max(t for t in row if t<=y) for row in paths}
            assert len(chosen)==len(paths)
            assert all(t*max(primes)>=min(y,Q) for t in chosen)
            k+=1
    print('cyclic transitions',k)
