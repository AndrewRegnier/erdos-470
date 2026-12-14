"""Finite controls for the dense-prime and last-gap arguments."""
from math import isqrt, gcd
from collections import Counter
from itertools import combinations
assert __debug__
def prime(x):
    return x>1 and all(x%k for k in range(2,isqrt(x)+1))
def primes(a,b):
    return [p for p in range(a,b+1) if prime(p)]
def radius(ds):
    total=sum(ds)
    b=1
    for d in ds:b|=b<<d
    R=((~b)&((1<<(1+total//2))-1)).bit_length()
    assert R<=total//2 and (b>>R)&((1<<(total-2*R+1))-1)==(1<<(total-2*R+1))-1
    return R
def band(B):
    ps=primes(B,8*B)
    small=ps[:len(ps)//2]
    reserve=small[:len(small)//3]
    use=small[len(reserve):]
    A=Counter(x+y for x,y in combinations(use,2))
    pop=sorted(n for n in A if A[n]>=5)
    a,d=pop[0],pop[-1]-pop[0]
    g=gcd(*(x-a for x in pop))
    U={(x-a)%d for x in pop}
    covered={0};k=0
    while len(covered)<d//g:
        k+=1
        covered={(x+y)%d for x in covered for y in U}
        assert k<=2*d//len(U)+1
    assert len(reserve)>=g-1
    # Explicit subset sums check the endpoint claim for the finite set.
    print('band',B,len(ps),'popular',len(pop),'g',g,'k',k,'radius',radius(ps))

def interval(lo,hi):return ((1<<(hi-lo+1))-1)<<lo
def test(m,R,q,r):
    D=2;T=m-D;s=T+m;K=D+2*R+3
    assert m<=q<s-2*R and q<r and prime(q) and prime(r)
    starts=list(range(R,T-R-K+1))+list(range(m+R,s-R-K+1))
    b=interval(R,T-R)|interval(m+R,s-R)
    z=0
    for t in range(R,T-R+1):z|=b<<(q*t)
    # Verify every residue and each endpoint using a block of K+1 shifts.
    residues={x%q for x in range(s+1) if b>>x&1}
    assert q-len(residues)<=K
    assert len({(x+i*r)%q for x in residues for i in range(K+1)})==q
    z0=0
    for t in range(K+1):z0|=z<<(r*t)
    L=K*r+(R+2)*q;H=(T-R)*q
    assert (z0&interval(L,H))==interval(L,H)
    assert all((y-x)*r<=H-L+1 for x,y in zip(starts,starts[1:]))
    assert starts[-1]*r+H>s*(q+1)
    return len(starts)
if __name__=='__main__':
    for B in [64,128,256,512,1024]:band(B)
    n=k=0
    for m in [101,139,203]:
        for R in [3,5,7]:
            for q in primes(m,2*m-3-2*R)[::3]:
                for r in primes(q+1,2*q)[:3]:
                    n+=1;k+=test(m,R,q,r)
    print('synthetic two-prime tests',n,'sliding blocks',k)
