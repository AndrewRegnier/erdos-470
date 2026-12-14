"""Remaining supports for the square exclusion. Requires python-flint."""
from collections import Counter
from functools import lru_cache
from math import prod,gcd
import fifteen as lib
from fifteen import X,after,div,local
assert __debug__

def seed(L):
    f={p:2 for p in L}
    ds=div(f)
    n=ds.pop()
    bits=1
    total=gap=0
    c=None
    for d in ds:
        gap=max(gap,d-total)
        if c is None:
            bits |= bits<<d
        elif d>total-2*c+1:
            return None
        total+=d
        if c is None and (total>=300000 or d==ds[-1]):
            holes=((1<<(total//2+1))-1)&~bits
            c=holes.bit_length()
            if 2*c>total:return None
    width=total-2*c+1
    if width*5<2*n or gap>16:return None
    for p in L:
        subtotal=0
        C=div({q:2 for q in L if q!=p})
        for d in sorted([n]+[i*p**3 for i in C[:-1]]):
            if d>width+subtotal:return None
            subtotal+=d
        if 3*subtotal<n*p:return None
    return c,[i for i in range(33,c,2) if (holes>>i)&1]

def sat(L,u,v,n):
    if n>X:return False
    p=after(L[-1])
    while u<=2*v and n*p*p<=X:
        u*=p
        v*=p-1
        n*=p*p
        p=after(p)
    return u>2*v

def rows(L,first):
    if len(L)>=4:
        r=seed(L)
        if r:
            yield L,r
            return
    u=prod(L)
    v=prod(p-1 for p in L)
    assert u<=2*v,L
    q=first
    while sat(L+[q],u*q,v*(q-1),(u*q)**2):
        yield from rows(L+[q],after(q))
        q=after(q)

@lru_cache(None)
def opts(p,E):
    a=p*p
    out=[]
    while a<=X:
        h=(p*a-1)//(p-1)
        if local(h,E) is not None:out.append((a,h))
        a*=p*p
    return out

def viable(L,E):
    n=prod(L)**2
    A=[[a for a,h in opts(p,E) if E%gcd(n,h)==0] for p in L]
    return all(A) and sat(L,prod(L),prod(p-1 for p in L),prod(v[0] for v in A))

def extend(L,E,i,n,s,hs):
    R=L[i:]
    if not sat(L,s*prod(R),n*prod(p-1 for p in R),n*prod(R)**2):return
    if not R:
        lib.visit(n,s,L[-1],E,hs)
        return
    for a,h in opts(L[i],E):
        if n*a>X:break
        if E%gcd(s*h,n*a)==0:
            extend(L,E,i+1,n*a,s*h,hs+(h,))

def check(L,first):
    counts=Counter()
    for primes,(c,holes) in rows(L,first):
        assert 25000000<prod(primes)**2 and c<=400
        counts[len(primes)]+=1
        counts['holes']+=len(holes)
        for E in holes:
            if viable(primes,E):
                counts['retained']+=1
                lib.c=Counter()
                extend(primes,E,0,1,1,())
                counts.update(lib.c)
    print('initial prefix',L,'next from',first,counts)

if __name__=='__main__':
    assert 3**48>10**22 and 9*11**22>10**22 and 5**32>10**22
    assert 25000000*625000**10>X
    lib.c=Counter()
    for a in range(2,48,2):
        for k in range(3,11):
            lib.go(3**a,(3**(a+1)-1)//2,7,k,320,10**22)
    print('deficiencies with 3',lib.c)
    lib.c=Counter()
    for k in range(4,16):lib.go(1,1,3,k,320,10**22)
    print('deficiencies without 3',lib.c)
    check([3],11)
    check([],5)
