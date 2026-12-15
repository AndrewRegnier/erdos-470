"""Exact-length squarefree floor search for the half-gap obstruction."""
from math import isqrt
from functools import lru_cache
import sys
from time import process_time
assert __debug__
@lru_cache(None)
def prime(q):
    return q>=3 and q%2 and all(q%d for d in range(3,isqrt(q)+1,2))
def nxt(x):
    while not prime(x):x+=2
    return x
def visit(c,s,fs,r):
    global nodes,best,seen,high,half
    nodes+=1
    d=2*c-s
    if d<=0:return
    if r==1:
        q,w=divmod(2*c,d)
        if not w or q<=fs[-1] or not prime(q):return
        n=c*q
        h=d-w
        assert h==2*n-s*(q+1) and 0<h and q*q*h<2*n
        seen+=1
        digits=[1]
        for p in fs+[q]:
            digits += [x*p for x in digits]
        a=0; g=0
        for b in sorted(digits)[:-1]:
            if b-a>g:g=b-a
            a+=b
        assert n-a==h
        if g*best[1]>h*best[0]:best=(g,h,n,fs+[q])
        if 20*g>9*h:
            high+=1
            print('near',g,h,n,fs+[q],flush=True)
        half+=int(2*g>h)
        return
    # Any completion needs I(C)>2-2/q before appending largest q.
    # The smallest r admissible primes maximize I(C) and minimize q.
    x=nxt(max((fs[-1] if fs else 1)+2,(s//d+1)|1))
    row=[]
    while True:
        while len(row)<r:
            row.append(x)
            x=nxt(x+2)
        top=s; bot=c
        for z in row[:-1]:
            top*=z+1;bot*=z
        if top*row[-1]<=2*bot*(row[-1]-1):return
        z=row.pop(0)
        visit(c*z,s*(z+1),fs+[z],r-1)
for r in range(4,int(sys.argv[1])+1):
    best=(0,1);seen=high=half=nodes=0
    start=process_time()
    visit(1,1,[],r)
    print('rank',r,'nodes',nodes,'floors',seen,'over45',high,'over50',half,'best',best,'cpu',round(process_time()-start,4),flush=True)
