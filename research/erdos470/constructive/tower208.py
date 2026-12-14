"""Prune arbitrary U by lower charge on its first unaccounted divisor."""
from triple208 import *
from itertools import product
from math import prod,gcd
from functools import lru_cache
from bisect import bisect_left
from sys import argv
def powers(p,L):
    a=[1]
    while a[-1]*p<=L:a.append(a[-1]*p)
    return a
def states(t,B):
    if t is None:
        yield [1],[1],1,F(B+1,B),False
        return
    u=powers(t,max(M,t*t))
    for x in u[1:]:
        for y in u[1:]:
            if x>y:continue
            low=F(t*y-1,(t-1)*y)
            yield powers(t,x),powers(t,y//x),low,low if y<u[-1] else F(t,t-1),x!=u[-1]
def bound(p,q,r,B):
    candidates=[j for j in range(3,B+1,2) if prime(j) and j not in (p,q,r)]
    attempts=0
    for w in product(*(states(t,B) for t in (p,q,r))):
        Z=prod(a[0][-1] for a in w)
        lo=prod(a[2] for a in w);hi=prod(a[3] for a in w)
        if lo>=2:continue
        
        D=sorted(prod(s) for s in product(*(a[0] for a in w)))
        E=sorted(prod(s) for s in product(*(a[1] for a in w)))
        c=[0]
        for d in D:c.append(c[-1]+d)
        @lru_cache(None)
        def cost(t):
            return sum(F(sum(s for s in D[:bisect_left(D,t*e)] if gcd(e,s)==1),e*t) for e in E)
        def visit(i,T,S,A):
            nonlocal attempts
            attempts+=1
            need=(2-2*(1-A)/(Z if r else Z*(B+1)))/hi
            if A>=1 or S*lo>=2:return
            if (need-S)*c[bisect_left(D,B+1)]<1-A and not (T==[1] and all(b[4] for b in w) and Z<=B and need>=1):
                raise ArithmeticError((p,q,r,Z,E,T,A,lo,hi))
            for j in range(i,len(candidates)):
                x=candidates[j]
                if (need-S)*c[bisect_left(D,x)]>=1-A:break
                y=x; t=T.copy();a=A;s=S
                while y<=B:
                    for v in T:
                        if v*y<=B:
                            t.append(v*y);s+=F(1,v*y);a+=cost(v*y)
                    if a>=1 or s*lo>=2:break
                    visit(j+1,t,s,a)
                    y*=x
        visit(0,[1],F(1),cost(1))
    return attempts
if __name__=='__main__':
 B=200;M=500
 for p in (3,5):
  for _,q,_ in possibilities(p):
   for r in [None]+[x for x in range(q+2,B+1,2) if prime(x)]:
    for M,L in ((500,B),(100000,3000),(10**7,20000)):
        try:
            if r is None:assert L==B
            print(p,q,r,M,L,bound(p,q,r,L),flush=True)
            break
        except ArithmeticError as err:
            if L==20000 or r is None: print("FAIL",err,flush=True);break
