"""Eliminate k=24 for d=1. Run python3 -B rootlift.py with assertions."""
from fractions import Fraction
from math import lcm, isqrt

k = 24
a = [Fraction(1)]
for i in range(1, k):
    a.append((Fraction(i%2)-sum(a[j]*a[i-j] for j in range(1,i)))/2)
D = lcm(*(x.denominator for x in a))
A = [int(D*x) for x in a]
assert D == 2**42 and A[-1]%2 and all(x%2==0 for x in A[:-1])
assert max(map(abs,A)) < 300*D
for i in range(k):
    assert sum(A[j]*A[i-j] for j in range(i+1)) == D*D*(i%2 or i==0)

def poly(x):
    # A(q)/q^k at x=1/q
    v=0
    for c in A:
        v=(v+c)*x%D
    return v

def lift(h):
    # A(1/x)*x^k + h = 0 mod D
    x=1
    deriv=sum((k-i)*c for i,c in enumerate(A))
    assert deriv%2
    for b in (2,4,8,16,32,42):
        y=0
        for i,c in enumerate(A):
            y=(y*x+(k-i)*c)%D
        x=(x-(poly(x)+h)*pow(y,-1,1<<b))%(1<<b)
    assert (poly(x)+h)%D==0
    return pow(x,-1,D)

def test(t):
    q=2*t*t-1
    if q<=10**9:
        return False
    h=poly(pow(q,-1,D))
    if min(h,D-h)*t>=D:
        return False
    G=1+sum(q**j for j in range(1,2*k,2))
    assert isqrt(G)**2!=G, t
    return True

def run():
    B=1<<18
    # Small t, step through q=1 mod 24. Exclude multiples of three.
    count=0
    exact=0
    for t in range(22361,D//B,2):
        if t%3:
            count+=1
            exact+=test(t)
    print('small t',count,'exact',exact)
    # Large t. Lift h in each sign, then recover odd square roots.
    count=exact=0
    for h in range(1,B,2):
        for H in (h,-h):
            q=lift(H)
            if q%16!=1:
                continue
            z=(q+1)//2
            r=1
            for i in range(3,41):
                if (r*r-z)&(1<<i):
                    r+=1<<(i-1)
            assert (r*r-z)%(D//2)==0
            for t0 in (r,D//4-r):
                for t in range(t0,D//h+1,D//4):
                    if t>=D//B and t%3:
                        count+=1
                        exact+=test(t)
    print('large t',count,'exact',exact)
if __name__=='__main__':
    run()
