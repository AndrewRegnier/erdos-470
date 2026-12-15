"""Exact-length independent check for odd squarefree deficiency two."""
from functools import lru_cache
from math import gcd, isqrt, prod
from hashlib import sha256
import sys
assert __debug__
@lru_cache(None)
def prime(n):
    if n<2 or n%2==0:return n==2
    return all(n%d for d in range(3,isqrt(n)+1,2))
def allowed(c,n):
    while gcd(c,n+1)!=1 or not prime(n):
        n+=2
    return n
def visit(c,s,last,left):
    global nodes,tests
    nodes+=1
    if s>=2*c:return
    if left==1:
        # (q+1)(c-s/2)=c+1
        r,rem=divmod(c+1,c-s//2)
        if not rem and r>last+1:
            tests+=1
            if prime(r-1):
                raise AssertionError((c,r-1))
        return
    row=[]
    x=last+2
    while True:
        while len(row)<left:
            a=allowed(c,x)
            row.append(a)
            x=a+2
        # This is the smallest possible product and greatest index
        # among completions of exactly this length with this lower bound.
        if 2*c*prod(row)>s*prod(v+1 for v in row)+2:return
        t=row.pop(0)
        visit(c*t,s*(t+1),t,left-1)
for rank in range(2,25):
    nodes=tests=0
    visit(1,1,1,rank)
    print(rank,nodes,tests,flush=True)
print('no solutions, ranks 2 through 24')
