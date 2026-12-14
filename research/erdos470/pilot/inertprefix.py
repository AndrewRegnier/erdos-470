"""Finite arithmetic controls for inertprefix.md. No analytic bounds tested."""
from math import gcd, factorial
from fractions import Fraction as F
from collections import Counter
from itertools import product
assert __debug__
def primes(n):
    a=bytearray([1])*(n+1)
    for q in range(2,n+1):
        if a[q]:
            yield q
            a[q*q:n+1:q]=bytes(max(0,(n-q*q)//q+1))

def symbol(d,r):
    x=pow(d,(r-1)//2,r)
    return -1 if x==r-1 else x

c=Counter()
# Character on units of the tester progression. For d=2u, u odd
# squarefree, evaluate the Jacobi character by reciprocity.
for u in (-35,-15,-7,-5,-3,-1,1,3,5,7,15,35):
    for q in (3,5,7,11,13):
        m=8*abs(u)*q//gcd(abs(u),q)
        h=Counter()
        for a in range(1,m,q):
            if gcd(a,m)!=1:continue
            v=(-1)**(((a*a-1)//8+((u-1)//2)*((a-1)//2))%2)
            for p in (3,5,7):
                if u%p==0:v*=symbol(a,p)
            h[v]+=1
        assert h[-1]==h[1]>0
        c['progressions']+=1

# Enumerate all nontrivial order-q residues, check sigma and the square obstruction.
for r in primes(1300):
    if r==2:continue
    squares={x*x%r for x in range(r)}
    for q in (3,5,7,11,13):
        if (r-1)%q:continue
        roots=[x for x in range(2,r) if pow(x,q,r)==1]
        assert len(roots)==q-1
        for x in roots:
            for a in (q-1,2*q-1,3*q-1):
                assert sum(pow(x,j,r) for j in range(a+1))%r==0
                c['local_orders']+=1
        for K,E in ((1,-1),(1,3),(1,5),(3,2),(15,2),(21,2),(35,-9)):
            if symbol(-2*K*E,r)==-1:
                assert all((2*K*z+E)%r for z in squares)
                c['inert']+=1

# Expand the reciprocal high moment and check the dyadic l2 bound.
ps=(7,13,19,31,37)
for k in range(1,7):
    counts=Counter()
    for t in product(ps,repeat=k):
        n=1
        for p in t:n*=p
        counts[n]+=1
    assert max(counts.values())<=factorial(k)
    for r in (17,23,29,41):
        left=sum(F(symbol(p,r),p) for p in ps)**k
        right=sum(F(a*symbol(n%r,r),n) for n,a in counts.items())
        assert left==right
        c['moment']+=1
    for j in {n.bit_length()-1 for n in counts}:
        ns=[n for n in counts if n.bit_length()==j+1]
        assert (1<<j)*sum(F(counts[n],n)**2 for n in ns)<=factorial(k)*sum(F(counts[n],n) for n in ns)
        c['dyadic']+=1
print(dict(c))
