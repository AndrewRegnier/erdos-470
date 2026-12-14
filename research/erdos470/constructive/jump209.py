"""Finite large-jump tests. All claims checked with exact integers."""
from math import isqrt
assert __debug__
def prime(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))

def seed(m):
    ds=[d for d in range(1,m+1) if m%d==0]
    bits=1
    for d in ds:
        bits |= bits<<d
        if d in (ds[-2],m):
            total=bits.bit_length()-1
            vals=[j for j in range(total+1) if (bits>>j)&1]
            assert max(y-x for x,y in zip(vals,vals[1:]))<=(6 if d==m else 2)
            if d!=m:assert all(bits>>j&1 for j in range(3,total-2))
    return sum(ds)

def window(m,S,tail):
    # Start with proper digits of the unscaled seed and the first and fourth prime blocks.
    # For fixed j=i+k, vary i,k in [3,R-3]. Each coefficient
    # pair permits every unscaled seed sum in [3,R-3].
    a,b=tail[0],tail[3]
    R=S-m
    assert S+1<a<b and b-a<=R-5
    total=R*(1+a+b)
    end=-1
    for j in range(6,R+1):
        low=3+a*j+(b-a)*max(3,j-R+3)
        high=R-3+a*j+(b-a)*min(R-3,j-3)
        if low>end+1:L=low
        end=high
    # The last merged interval crosses the midpoint. Reflect it.
    assert 2*L<=total<=2*end
    for x in (m,m*a,m*b):
        assert total-2*L+1>=x
        total+=x
    ds=[1]
    for p in tail:ds += [p*d for d in ds]
    ds.sort()
    assert ds[1:5]==tail[:4]
    deferred=[]
    for d in ds[1:]:
        if d in (a,b):continue
        # First insert the proper block with gap 2*d.
        assert total-2*L+1>=2*d
        total+=d*R
        if d!=ds[-1]:deferred.append(m*d)
        while deferred and total-2*L+1>=deferred[0]:
            total+=deferred.pop(0)
    assert not deferred
    return L,total

for m in (315,1155):
    S=seed(m)
    primes=[t for t in range(S+1,S+1601,2) if prime(t)]
    stats=[]
    for start in range(32):
        n,s=m,S
        tail=[]
        for p in primes[start:]:
            if (p+1)*s>=2*p*n:break
            tail.append(p)
            n*=p
            s*=p+1
        d=2*n-s
        assert d>0 and p*d<s and p>tail[-1]
        L,R=window(m,S,tail)
        assert R==s-n
        # Verify all abundant fresh odd primes by exhausting
        # E<L and E>R-L. The remaining E use v=0 directly.
        upper=(s-1)//d
        A=upper
        while n%A==0 or not prime(A):A-=1
        assert A>=p and s-d*A>=L
        assert s-d*A<=R-L
        # For smaller A the excess can exceed the whole unscaled
        # layer. Both v and E-A*v use proper n-divisors only.
        scaled=required=0
        for t in range(3,(s-R+L-1)//d+1,2):
            if n%t==0 or not prime(t):continue
            E=s-d*t
            v=max(L,(E-R+L+t-1)//t)
            assert L<=v<=R-L and L<=E-t*v<=R-L
            scaled+=1
            required+=int(E>R)
        stats.append((tail[0],len(tail),L,A,s-d*A,scaled,required))
        if not start:print('first',m,tail,'L A E scaled required',*stats[-1][2:])
    print('seed',m,'S',S,'bases',len(stats),'ranges (first, length, L, largest A, E, scaled count, required)',[(min(col),max(col)) for col in zip(*stats)],'scaled total',sum(row[-2] for row in stats),'required total',sum(row[-1] for row in stats))
