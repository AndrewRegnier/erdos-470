"""Exact finite part of the odd two-prime equality/violation exclusion."""
from fractions import Fraction as F
from math import gcd
from itertools import product
assert __debug__
def prime(n):return n>1 and all(n%i for i in range(2,int(n**.5)+1))
def powers(p,L):
    z=1
    while z<=L:
        yield z
        z*=p
def small(p):
    # enumerate only V with its full powers below p
    def rec(i,D):
        if sum(D)>=2*max(D):return
        if i>=p:
            V=max(D); gap=max(d-sum(t for t in D if t<d) for d in D)
            if V==1 or gap<=2*V-sum(D):yield D
            return
        yield from rec(i+2,D)
        if prime(i):
            A=D.copy()
            for z in list(powers(i,p-1))[1:]:
                A.extend(t*z for t in D)
                yield from rec(i+2,A)
    for D in rec(3,[1]):
        T=sum((F(1,d) for d in D if d<p),F(0))
        if T<=2-F(4,p):continue
        q=p+2
        while True:
            f=(2-F(1,p*q))*(1-F(1,p))*(1-F(1,q))
            if T<=f-(2-f)/p: break
            if prime(q) and sum(F(p,d) for d in D if d>p)<2-max(f,F(sum(D),max(D))):yield p,q,max(D)
            q+=2
pairs=[t for p in range(3,42,2) if prime(p) for t in small(p)]
print('small primes',pairs,flush=True)
assert len(pairs)==7 and max(q for p,q,V in pairs)<=200
def vals(p,a):
    return [p**i for i in range(a+1)]
def charge(t,D):
    return F(sum(s for s in D if s<t and gcd(s,t)==1),t)
def sigma(p,a):return F(p**(a+1)-1,p**a*(p-1))
def boxes(p,L):
    # low exponent for k, low and high index on m, guaranteed shared powers in v
    h=len(list(powers(p,L)))-1
    for a in range(1,h+1):
        for A in range(a,h+1):
            yield a,sigma(p,A),sigma(p,A) if A<h else F(p,p-1),vals(p,A-a)
def large(p,q):
    L=200; trials=0
    primes=[x for x in range(3,L+1,2) if prime(x) and x not in (p,q)]
    for (a,l,h,J),(b,u,w,K) in product(boxes(p,L),boxes(q,L)):
        D=[i*j for i in vals(p,a) for j in vals(q,b)]
        E=[i*j for i in J for j in K]
        C=sum(d for d in D if d<=L)
        need=(2-F(1,p**a*q**b))/(h*w)
        def cost(t):return sum(charge(t*e,D) for e in E)
        def visit(idx,T,S,B):
            nonlocal trials
            trials+=1
            if B>=1 or l*u*S>=2:return
            if S+(1-B)/C>need:raise ArithmeticError((p,q,a,b,l,h,u,w,T,S,B,C))
            for j in range(idx,len(primes)):
                x=primes[j]
                A=T.copy();Z=S;Y=B
                for z in list(powers(x,L))[1:]:
                    for t in T:
                        if t*z<=L:
                            A.append(t*z);Z+=F(1,t*z);Y+=cost(t*z)
                    if Y>=1 or l*u*Z>=2:break
                    visit(j+1,A,Z,Y)
        visit(0,[1],F(1),cost(1))
    return trials
for p,q,V in pairs:print(p,q,large(p,q),flush=True)
