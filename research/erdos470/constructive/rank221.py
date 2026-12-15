"""Independent odd-squarefree half-gap replay, with no prime or size cutoff."""
from math import gcd, prod, isqrt
from itertools import combinations
from functools import lru_cache
from hashlib import sha256
from collections import Counter

assert __debug__

@lru_cache(None)
def prime(p):
    return p > 2 and p%2==1 and all(p%i for i in range(3,isqrt(p)+1,2))

def spacing(f):
    # Subtract proper digits from their total, in descending order.
    v=prod(f)
    full=prod(p+1 for p in f)
    left=full-v
    best=0
    proper=sorted((prod(t) for i in range(len(f)) for t in combinations(f,i)),reverse=True)
    for t in proper:
        left-=t
        best=max(best,t-left)
    assert left==0 and best>=1
    return best

def cert(f,m,s):
    # Preserve the Run 220 partition to compare the entire direct ledger.
    g=spacing(f)
    R=s-m
    d=m-R
    w=(2*m+s)//d
    h=gcd(2*m,s)
    if h<2*g or w>R or g*w>s or (g+1)*R<g*m:
        return False
    # For p, then q, check the two insertion budgets independently.
    # For q, R(mp)>=p*R and q<2mp/h.
    bound=(2*s-1)//d
    assert g>=2 and g*d<=R and bound<=R and g*bound<=s
    assert 2*m<=h*R and 2*g*m<=h*s
    return True

def traverse(f,left):
    m=prod(f)
    s=prod(p+1 for p in f)
    assert s<2*m
    previous=f[-1] if f else 1
    if left==1:
        q,e=divmod(2*m,2*m-s)
        if e and q>previous and prime(q):
            v=m*q
            d=2*v-s*(q+1)
            assert 0<d and q*q*d<2*v
            k=spacing(f+(q,))
            assert 2*k<=d
            count['direct']+=1
            ledger.update(f'{v} {k} {d}\n'.encode())
        return
    # Minimal admissible odd next factor. Upper envelope for earlier factors
    # uses arithmetic progression p,p+2,...,p+2(left-1), not primality.
    p=max(previous+2, ((s//(2*m-s))+1)|1)
    if rank==8 and left==2 and p*(2*m-s)<2*s and cert(f,m,s):
        count['cert']+=1
        return
    while True:
        odds=range(p,p+2*(left-1),2)
        z=p+2*(left-1)
        if s*prod(t+1 for t in odds)*z<=2*m*prod(odds)*(z-1):
            break
        if prime(p):
            traverse(f+(p,),left-1)
        p+=2

expected=['3b117d1653c4c9926801a040c6e4aadbcb1c03d68a5c9c9294113ea0fd815343', '7c89dcad54ad3291646840d07d7a052147395dcff2e6bca026cc95952685f829', 'b352611c224de3213942795531b176e43e2e4adb8cb0b35be3650ac3ce9b7a3b', 'f5bb99199a078d9e5a1f2d60390ee8eaae7785d3d16c33d6ea2d872bdd9ee0dd', '80cb975f86e9830f244123a10d101ebc92e92d15e798756667af46b21523bd1c']
for rank in range(4,9):
    ledger=sha256()
    count=Counter()
    traverse((),rank)
    print(rank,dict(count),ledger.hexdigest(),flush=True)
    assert ledger.hexdigest()==expected[rank-4]
print('five independent direct ledgers match')
