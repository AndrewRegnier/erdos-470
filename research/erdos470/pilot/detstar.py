"""Exact checks for detstar.md. Run python3 -B detstar.py."""
from math import prod
from fractions import Fraction
from splitlift import prime,sigma
assert __debug__

def check(factors,tail,h,A,J):
    m=prod(p**e for p,e in factors)
    Q=prod(tail)
    n=m*Q
    P=max(tail)
    k=len(tail)
    assert all(prime(p) for p in tail+[p for p,e in factors])
    assert len(set(tail+[p for p,e in factors]))==k+len(factors)
    E=sigma(m)*prod(p+1 for p in tail)-2*n
    assert 0<E<2*n//P
    assert all((2*n+E)*p<2*n*(p+1) for p in tail)
    assert all(sigma(m//p)*prod(r+1 for r in tail)<2*(n//p) for p,e in factors)
    K=max(2,Fraction(P,sigma(m)))
    D=[1]
    for p,e in factors:
        K=max(K,Fraction(p,sum(D)))
        assert p<=1+J*sum(D)
        D=[d*p**i for i in range(e+1) for d in D]
    assert k-h>=K and sigma(m)==sum(D)
    S={0:()}
    for p in tail[:h]:
        S.update({x+p:y+(p,) for x,y in S.items()})
    assert all(A+2*j in S for j in range(J+1))
    a=A*sum(D)
    W=2*J*sum(D)+1
    assert a<=E and W>=P
    blocks=[prod((tail+tail)[i:i+j]) for i in range(h,k) for j in range(1,k)]
    coins=sorted(b*d for b in blocks for d in D if b*d<=2*n//P)
    assert len(set(coins))==len(coins)
    assert all(x<n and n%x==0 for x in coins)
    for x in coins:
        assert x<=W+1
        W+=x
    assert W>=2*n//P
    used=[]
    left=E-a
    for x in reversed(coins):
        if x<=left:
            used.append(x)
            left-=x
    if left%2:used.append(1)
    rem=left//2
    for d in sorted(D,reverse=True):
        j=min(J,rem//d)
        rem-=j*d
        used.extend(p*d for p in S[A+2*j])
    assert rem==0 and len(set(used))==len(used)
    assert sum(used)==E and all(d<n and n%d==0 for d in used)
    print('n',n,'E',E,'K',K,'reserved starts',k-h,'reserved coins',len(coins))
    print('seed',a,'through',a+2*J*sum(D)+1,'witness terms',len(used))
    print('witness',sorted(used))

if __name__=='__main__':
    check([(3,2),(5,1),(7,1)],[617,619,641,643,613,631,647],4,1258,2)
    check([(p,1) for p in [5,7,11,13,17,19,23]],
          [137,139,149,151,157,163,167,173,179,181,191],6,443,4)

def replacement(qs,d):
    q=qs[0]
    inside=[p for p in qs if d%p==0]
    outside=[p for p in qs if d%p]
    r,s=inside[-1],inside[-2]
    if q not in inside:
        bs=[d//p*q for p in inside]
        for p in outside[1:]:
            if p<r:bs.append(d//r*p)
            else:bs.append(d//(r*s)*p*(q if p*q<r*s else 1))
    else:
        c=outside[0]
        bs=[d//r*p if p<r else d//(q*r)*p for p in outside]
        bs.extend(d//p*c if c<p else d//(p*q)*c for p in inside[1:-1])
        bs.append(d//q)
    assert len(set(bs))==len(qs)-1
    assert all(prod(qs)%b==0 and d<=b*q and b<d for b in bs)

if __name__=='__main__':
    from itertools import combinations
    count=0
    for qs in [[11,13,17,19,23,29,31],[17,19,23,29,31,37,41,43,47,53,59,61,67]]:
        assert qs[0]**3>qs[-1]**2 and all(prime(q) for q in qs)
        for j in range(2,len(qs)):
            for block in combinations(qs,j):
                replacement(qs,prod(block))
                count+=1
    print('replacement checks',count)
